#!/usr/bin/env python3
"""pre_publish_gate_check.py 링크 확인(게이트 ③) 단위 테스트 (stdlib unittest).

실행: python3 tools/test_pre_publish_gate_check.py
로컬 HTTP 서버로 HEAD 200 / GET 404(Blogger GSE 패턴), 브라우저 UA 차단·감사 UA 정상,
리다이렉트 최종 URL 판정 등을 검증한다.
"""
import http.server
import os
import sys
import threading
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pre_publish_gate_check as gate_mod  # noqa: E402


class _Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):  # 테스트 출력 정적 유지
        pass

    def _ua(self):
        return self.headers.get("User-Agent", "")

    def _send(self, code, body=b"ok", extra=None):
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            try:
                self.wfile.write(body)
            except Exception:
                pass

    def do_HEAD(self):
        path = self.path
        if path == "/head200-get404":
            # Blogger GSE: HEAD에는 200(content-length 0), GET에는 404
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if path == "/head-forbidden":
            self._send(405)
            return
        self._send(200)

    def do_GET(self):
        path = self.path
        ua = self._ua()
        if path == "/ok":
            self._send(200, b"<html>ok</html>")
        elif path == "/big":
            # 대용량 응답: 앞부분만 읽고 연결을 닫는지 확인용
            chunk = b"x" * 65536
            total = 4 * 1024 * 1024
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(total))
            self.end_headers()
            sent = 0
            try:
                while sent < total:
                    self.wfile.write(chunk)
                    sent += len(chunk)
            except Exception:
                pass
        elif path == "/head200-get404":
            self._send(404, b"not found")
        elif path == "/head-forbidden":
            self._send(200, b"ok")
        elif path == "/block-browser":
            # CDC 패턴: 브라우저 UA는 403, 일반 UA는 200
            if "Chrome/124" in ua:
                self._send(403, b"blocked")
            else:
                self._send(200, b"ok")
        elif path == "/block-both":
            self._send(403, b"blocked")
        elif path == "/browser404-audit403":
            if "Chrome/124" in ua:
                self._send(404, b"not found")
            else:
                self._send(403, b"blocked")
        elif path == "/redirect-to-404":
            self._send(302, b"", {"Location": "/head200-get404"})
        elif path == "/redirect-to-200":
            self._send(301, b"", {"Location": "/ok"})
        elif path == "/loop-a":
            self._send(302, b"", {"Location": "/loop-b"})
        elif path == "/loop-b":
            self._send(302, b"", {"Location": "/loop-a"})
        else:
            self._send(404, b"not found")


class GateLinkCheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        cls.port = cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.port}"

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def test_head200_get404_is_fail(self):
        """HEAD 200이어도 GET 404면 FAIL (blog-post_29 내부링크 오탐 회귀 방지)."""
        st, err, final = gate_mod.check_url_status(self.base + "/head200-get404", timeout=5)
        self.assertEqual((st, err), (404, ""))
        self.assertEqual(gate_mod.classify_status(st, err), "FAIL")

    def test_uses_get_not_head(self):
        """HEAD를 405로 막는 서버도 GET 200이면 정상."""
        st, err, _ = gate_mod.check_url_status(self.base + "/head-forbidden", timeout=5)
        self.assertEqual((st, err), (200, ""))

    def test_ok_link(self):
        st, err, _ = gate_mod.check_url_status(self.base + "/ok", timeout=5)
        self.assertEqual((st, err), (200, ""))

    def test_large_response_prefix_read(self):
        """대용량 페이지도 앞부분만 읽고 200으로 끝난다."""
        st, err, _ = gate_mod.check_url_status(self.base + "/big", timeout=5)
        self.assertEqual((st, err), (200, ""))

    def test_browser_blocked_but_audit_ua_ok(self):
        """브라우저 UA 403이어도 감사 UA GET 200이면 정상(CDC 패턴)."""
        st, err, _ = gate_mod.check_url_status(self.base + "/block-browser", timeout=5)
        self.assertEqual((st, err), (200, ""))
        self.assertEqual(gate_mod.classify_status(st, err), "OK")

    def test_both_blocked_is_warn(self):
        st, err, _ = gate_mod.check_url_status(self.base + "/block-both", timeout=5)
        self.assertEqual((st, err), (403, ""))
        self.assertEqual(gate_mod.classify_status(st, err), "WARN")

    def test_prefers_definitive_404_over_block_403(self):
        """브라우저 UA 404 · 감사 UA 403이면 404 FAIL로 판정."""
        st, err, _ = gate_mod.check_url_status(self.base + "/browser404-audit403", timeout=5)
        self.assertEqual((st, err), (404, ""))
        self.assertEqual(gate_mod.classify_status(st, err), "FAIL")

    def test_redirect_to_404_judged_by_final_status(self):
        st, err, final = gate_mod.check_url_status(self.base + "/redirect-to-404", timeout=5)
        self.assertEqual((st, err), (404, ""))
        self.assertTrue(final.endswith("/head200-get404"), final)
        self.assertEqual(gate_mod.classify_status(st, err), "FAIL")

    def test_redirect_to_200_judged_by_final_status(self):
        st, err, final = gate_mod.check_url_status(self.base + "/redirect-to-200", timeout=5)
        self.assertEqual((st, err), (200, ""))
        self.assertTrue(final.endswith("/ok"), final)

    def test_redirect_loop_is_fail(self):
        st, err, _ = gate_mod.check_url_status(self.base + "/loop-a", timeout=5)
        self.assertEqual(gate_mod.classify_status(st, err), "FAIL")

    def test_gate_links_fails_on_broken_internal_link(self):
        html = (f'<div class="post-body">'
                f'<a href="{self.base}/ok">source</a>'
                f'<a href="{self.base}/head200-get404">broken</a>'
                f'</div>')
        doc = gate_mod.parse_html(html)
        body, _ = gate_mod.find_body(doc, "www")
        gate = gate_mod.Gate("links", "③ 링크·출처 HTTP 200")
        info = gate_mod.gate_links(gate, body, "www", False, 5)
        self.assertEqual(gate.fail_count, 1)
        fail_msgs = [f["message"] for f in gate.findings if f["level"] == "FAIL"]
        self.assertTrue(any("HTTP 404" in m for m in fail_msgs), fail_msgs)
        self.assertEqual(len(info["link_bad"]), 1)
        self.assertEqual(info["link_bad"][0]["status"], 404)

    def test_gate_links_records_redirect_as_ok(self):
        html = (f'<div class="post-body">'
                f'<a href="{self.base}/ok">source</a>'
                f'<a href="{self.base}/redirect-to-200">moved</a>'
                f'</div>')
        doc = gate_mod.parse_html(html)
        body, _ = gate_mod.find_body(doc, "www")
        gate = gate_mod.Gate("links", "③ 링크·출처 HTTP 200")
        info = gate_mod.gate_links(gate, body, "www", False, 5)
        self.assertEqual(gate.fail_count, 0)
        self.assertEqual(len(info["redirects"]), 1)
        self.assertTrue(info["redirects"][0]["final"].endswith("/ok"))
        self.assertEqual(info["redirects"][0]["status"], 200)


if __name__ == "__main__":
    unittest.main(verbosity=2)
