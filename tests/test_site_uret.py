"""
site_uret.py için sıfır bağımlılıklı unittest paketi (MIT Lisansı).

Copyright (c) 2026 Bahattin Yunus Çetin ve akademik-ayna katkıcıları

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SITE_URET_PATH = (
    REPO_ROOT
    / "araclar-ve-sablonlar"
    / "dogrulama-araclari"
    / "site_uret.py"
)


def _load_site_uret():
    spec = importlib.util.spec_from_file_location("site_uret", SITE_URET_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Modül yüklenemedi: {SITE_URET_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["site_uret"] = module
    spec.loader.exec_module(module)
    return module


site_uret = _load_site_uret()


class TestTurkishNormalizationAndSlug(unittest.TestCase):
    def test_turkish_slug_handles_dotted_capital_i_and_diacritics(self) -> None:
        self.assertEqual(
            site_uret.github_slug("İstanbul'da Şeffaf İlkeler ve Ölçüm"),
            "istanbulda-şeffaf-ilkeler-ve-ölçüm",
        )
        slug = site_uret.github_slug("İç İletişim")
        self.assertNotIn("\u0307", slug)
        self.assertEqual(slug, "iç-iletişim")

    def test_duplicate_headings_get_numbered_anchors(self) -> None:
        md = "# Ana Başlık\n\n## Özet\n\nMetin.\n\n## Özet\n\nİkinci."
        html_out, headings, title = site_uret.render_markdown(
            md, "README.md", {"README.md"}, set()
        )
        self.assertEqual(title, "Ana Başlık")
        self.assertIn('id="özet"', html_out)
        self.assertIn('id="özet-1"', html_out)
        self.assertEqual([h.slug for h in headings], ["ana-başlık", "özet", "özet-1"])

    def test_turkish_search_norm_folds_all_turkish_chars(self) -> None:
        self.assertEqual(
            site_uret.turkish_search_norm("İstanbul Öğrenci Şeffaflık Çalışması Işık ĞÜÖÇ"),
            "istanbul ogrenci seffaflik calismasi isik guoc",
        )


class TestMarkdownRendering(unittest.TestCase):
    def test_table_with_alignment_escaped_pipe_code_and_br(self) -> None:
        md = "\n".join(
            [
                "| Başlık | Sayı | İfade |",
                "| :--- | :---: | ---: |",
                r"| **A**<br>`b@ornek.edu.tr` | 12 | `x|y` ve a\|b |",
            ]
        )
        html_out, _, _ = site_uret.render_markdown(
            md, "arastirmalar/deneme.md", {"arastirmalar/deneme.md"}, set()
        )
        self.assertIn('<div class="table-wrap"><table>', html_out)
        self.assertIn('style="text-align:left"', html_out)
        self.assertIn('style="text-align:center"', html_out)
        self.assertIn('style="text-align:right"', html_out)
        self.assertIn("<strong>A</strong><br><code>b@ornek.edu.tr</code>", html_out)
        self.assertIn("<code>x|y</code> ve a|b", html_out)

    def test_nested_ordered_unordered_and_task_lists(self) -> None:
        md = "\n".join(
            [
                "- Ana madde 1",
                "  - Alt madde A",
                "  - Alt madde B",
                "- Ana madde 2",
                "",
                "1. Birinci",
                "2. İkinci",
                "",
                "- [x] Tamamlandı",
                "- [ ] Bekliyor",
            ]
        )
        html_out, _, _ = site_uret.render_markdown(
            md, "README.md", {"README.md"}, set()
        )
        self.assertEqual(html_out.count("<ul>"), 2)
        self.assertIn("<ol>", html_out)
        self.assertIn('class="contains-task-list"', html_out)
        self.assertIn('type="checkbox" disabled checked', html_out)
        self.assertIn('type="checkbox" disabled aria-label="Görev durumu"', html_out)

    def test_relative_md_links_and_images_and_remote_badge(self) -> None:
        pages = {
            "README.md",
            "vaka-taksonomisi/ogrenci-akademisyen.md",
            "arastirmalar/olcum.md",
        }
        imgs = {"kok-neden-buzdagi.jpg"}
        md = "\n".join(
            [
                "[Vaka](../vaka-taksonomisi/ogrenci-akademisyen.md#İç-Bölüm)",
                "",
                "![Buzdağı](../gorseller/kok-neden-buzdagi.jpg)",
                "",
                "![Rozet](https://img.shields.io/badge/Test-OK-success.svg)",
                "",
                "[Katkı](../CONTRIBUTING.md)",
            ]
        )
        html_out, _, _ = site_uret.render_markdown(
            md, "arastirmalar/olcum.md", pages, imgs
        )
        self.assertIn(
            'href="../vaka-taksonomisi/ogrenci-akademisyen.html#iç-bölüm"', html_out
        )
        self.assertIn('src="../../assets/gorseller/kok-neden-buzdagi.jpg"', html_out)
        self.assertIn('<span class="md-badge">Rozet</span>', html_out)
        self.assertNotIn('<img src="https://', html_out)
        self.assertIn("https://github.com/bahattinyunus/akademik-ayna/blob/main/CONTRIBUTING.md", html_out)

    def test_mermaid_block_rendered_without_external_js(self) -> None:
        md = "```mermaid\ngraph TD\n  A[Başlangıç] --> B[Sonuç]\n```"
        html_out, _, _ = site_uret.render_markdown(
            md, "README.md", {"README.md"}, set()
        )
        self.assertIn('<pre class="mermaid-kaynak"><code>', html_out)
        self.assertIn("Diyagram kaynağı (Mermaid)", html_out)
        self.assertNotIn("<script", html_out)

    def test_blockquote_and_snake_case_preserved(self) -> None:
        md = "> Önemli **not**: `ornek_veri_dosyasi.csv` ve a_b_c"
        html_out, _, _ = site_uret.render_markdown(
            md, "README.md", {"README.md"}, set()
        )
        self.assertIn("<blockquote>", html_out)
        self.assertIn("<strong>not</strong>", html_out)
        self.assertIn("<code>ornek_veri_dosyasi.csv</code>", html_out)
        self.assertIn("a_b_c", html_out)

    def test_details_summary_block_with_code_and_list(self) -> None:
        md = "\n".join(
            [
                "<details>",
                "<summary>Ayrıntılı **örnek** göster</summary>",
                "",
                "- Madde bir",
                "- Madde iki",
                "",
                "```text",
                "ic/dizin/",
                "└── dosya.md",
                "```",
                "",
                "</details>",
            ]
        )
        html_out, _, _ = site_uret.render_markdown(
            md, "README.md", {"README.md"}, set()
        )
        self.assertIn('<details class="md-details">', html_out)
        self.assertIn("<summary>Ayrıntılı <strong>örnek</strong> göster</summary>", html_out)
        self.assertIn('<div class="md-details-body">', html_out)
        self.assertIn("<li>Madde bir</li>", html_out)
        self.assertIn('<pre class="code-block" data-lang="text">', html_out)
        self.assertNotIn("&lt;details&gt;", html_out)
        plain = site_uret._md_to_plain_text(md)
        self.assertIn("Ayrıntılı örnek göster", plain)
        self.assertNotIn("<details>", plain)
        self.assertNotIn("<summary>", plain)


class TestCheckModeAndGeneratedSite(unittest.TestCase):
    def test_temp_build_and_check_detects_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Deneme\n\nÖrnek paragraf.\n", encoding="utf-8")
            (root / "gorseller").mkdir()
            (root / "gorseller" / "ornek.svg").write_text("<svg></svg>", encoding="utf-8")

            expected, count = site_uret.build_site_outputs(root)
            self.assertEqual(count, 1)
            site_uret.write_outputs(expected, root)
            self.assertEqual(site_uret.check_outputs(expected, root), [])

            # Değişiklik algılama
            readme_html = root / "docs" / "s" / "README.html"
            readme_html.write_text("bozuldu", encoding="utf-8")
            errs = site_uret.check_outputs(expected, root)
            self.assertTrue(any("[FARKLI]" in e for e in errs))

            # CRLF/LF toleransı doğrulaması
            site_uret.write_outputs(expected, root)
            crlf_bytes = expected[readme_html].replace(b"\n", b"\r\n")
            readme_html.write_bytes(crlf_bytes)
            self.assertEqual(site_uret.check_outputs(expected, root), [])

            # Fazla dosya algılama
            extra = root / "docs" / "s" / "eski.html"
            extra.write_text("eski", encoding="utf-8")
            errs = site_uret.check_outputs(expected, root)
            self.assertTrue(any("[FAZLA]" in e for e in errs))

    def test_generated_pages_include_theme_toggle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Tema Testi\n\nParagraf.\n", encoding="utf-8")
            expected, _ = site_uret.build_site_outputs(root)
            site_uret.write_outputs(expected, root)
            doc_html = (root / "docs" / "s" / "README.html").read_text(encoding="utf-8")
            idx_html = (root / "docs" / "s" / "index.html").read_text(encoding="utf-8")
            for content in (doc_html, idx_html):
                self.assertIn('id="theme-toggle"', content)
                self.assertIn("akademik-ayna-theme", content)
                self.assertIn('data-theme', content)

    def test_generated_html_has_no_external_resources(self) -> None:
        ext_re = re.compile(
            r"""(?:<script[^>]+src|<link[^>]+href|<img[^>]+src)\s*=\s*["']https?://""",
            re.IGNORECASE,
        )
        site_dir = REPO_ROOT / "docs" / "s"
        html_files = sorted(site_dir.rglob("*.html"))
        self.assertGreater(len(html_files), 10)
        for p in html_files:
            text = p.read_text(encoding="utf-8")
            self.assertIsNone(
                ext_re.search(text),
                f"Harici kaynak tespit edildi: {p.relative_to(REPO_ROOT).as_posix()}",
            )

    def test_site_uret_check_cli_exits_zero(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SITE_URET_PATH), "--check"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
