# -*- coding: utf-8 -*-
"""Renders the Dealer Guide (tools/guide_content.py) to static HTML.

Used by tools/build_site.py. Standard library only.
"""
import html
import os
import struct
from urllib.parse import quote

import guide_content as G

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = {"en": "assets/docs/Samurai_Auto_Export_Dealer_Guide_EN.pdf",
       "ja": "assets/docs/Samurai_Auto_Export_Dealer_Guide_JA.pdf"}

# UI strings that belong to the page chrome, not to the guide itself
UI = {
    "title": ("Dealer Guide — Japan-side sourcing for UK motor dealers | Samurai Auto Export",
              "仕入れガイド｜英国中古車販売店向け 日本側の車両調達・輸出手配 | Samurai Auto Export"),
    "description": ("Keep your suppliers and compare one vehicle. Japan-side sourcing, preparation and export arrangements for UK motor dealers: a 10% fee, minimum £500 per vehicle, with other costs quoted separately.",
                    "仕入先を変えずに、まずは1台だけ比較。英国中古車販売店向けに、日本国内での車両調達・点検・商品化・輸出を手配します。手数料は車両購入価格の10％（最低£500／台）、その他の費用は個別見積です。"),
    "skip": ("Skip to content", "本文へ移動"),
    "nav_label": ("Main", "メインナビゲーション"),
    "menu": ("Menu", "メニュー"),
    "nav": [(("Home", "ホーム"), "../"),
            (("Dealer Guide", "仕入れガイド"), None),
            (("Calculator", "費用シミュレーター"), "../#/calculator"),
            (("Process", "ご利用の流れ"), "../#/process"),
            (("About", "運営者情報"), "../#/company"),
            (("Request", "車両リクエスト"), "../#/request")],
    "lang_label": ("Language", "言語"),
    "toc_label": ("In this guide", "このガイドの内容"),
    "toc": [("start", ("Start with one vehicle", "まずは1台から")),
            ("cost-model", ("Cost model", "採算モデル")),
            ("cepa", ("0% duty", "関税0%の条件")),
            ("pricing", ("Our fee", "手数料")),
            ("price-comparison", ("Comparison", "他社比較")),
            ("japan-steps", ("How it works", "手配の流れ")),
            ("preparation", ("Preparation", "点検・商品化")),
            ("shipping", ("Shipping", "輸送・保険")),
            ("about", ("About us", "運営者")),
            ("faq", ("FAQ", "よくある質問")),
            ("quote", ("Request a quote", "見積もり相談"))],
    "email_label": ("Email", "メール"),
    "faq_h2": ("Frequently asked questions", "よくあるご質問"),
    "pdf_h2": ("Download this guide as a PDF", "このガイドをPDFでダウンロード"),
    "pdf_text": ("The same guide as a 26-page PDF, in English and in Japanese.", "同じ内容の26ページPDFです。英語版・日本語版があります。"),
    "pdf_en": ("English (PDF, 26 pages)", "英語版（PDF・26ページ）"),
    "pdf_ja": ("Japanese (PDF, 26 pages)", "日本語版（PDF・26ページ）"),
    "arrow_alt": ("becomes", "→"),
    "before": ("Before", "施工前"),
    "after": ("After", "施工後"),
    "illustrative": ("Illustrative image", "説明用イメージ"),
    "foot_nav_label": ("Site", "サイト内リンク"),
    "foot_links": [(("Home", "ホーム"), "../"),
                   (("Privacy Notice", "プライバシー通知"), "../#/privacy"),
                   (("About", "運営者情報"), "../#/company")],
    "top": ("Back to top", "ページの先頭へ"),
    "external": ("opens in a new tab", "新しいタブで開きます"),
}

IDX = {"en": 0, "ja": 1}


def jpeg_size(path):
    """(width, height) of a JPEG, read from its SOF marker."""
    with open(path, "rb") as f:
        data = f.read()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    raise ValueError("no SOF marker in " + path)


class Renderer:
    def __init__(self, lang, origin):
        self.lang = lang
        self.i = IDX[lang]
        self.origin = origin
        self.base = "../" if lang == "en" else "../../"       # to the site root
        self.other = "ja" if lang == "en" else "en"
        self.path = {"en": "dealer-guide/", "ja": "ja/dealer-guide/"}
        self.cta_count = 0
        self.sizes = {}

    # -- small helpers ------------------------------------------------------
    def e(self, pair):
        """Escaped text of an (en, ja) pair, or of a plain string."""
        v = pair if isinstance(pair, str) else pair[self.i]
        return html.escape(v, quote=False)

    def lines(self, pair):
        """An (en, ja) pair whose values may be a list of lines."""
        v = pair[self.i]
        if isinstance(v, str):
            return html.escape(v, quote=False)
        return "".join('<span class="ln">%s</span> ' % html.escape(x, quote=False) for x in v).rstrip()

    def paras(self, pair, cls=""):
        v = pair[self.i]
        if isinstance(v, str):
            v = [v]
        c = ' class="%s"' % cls if cls else ""
        return "".join("<p%s>%s</p>" % (c, html.escape(x, quote=False)) for x in v)

    def img(self, name, alt, cls="", eager=False, src=None):
        rel = src or "assets/img/guide/%s.jpg" % name
        if rel not in self.sizes:
            self.sizes[rel] = jpeg_size(os.path.join(ROOT, rel))
        w, h = self.sizes[rel]
        return '<img%s src="%s%s" alt="%s" width="%d" height="%d"%s decoding="async">' % (
            ' class="%s"' % cls if cls else "", self.base, rel, html.escape(alt[self.i], quote=True), w, h,
            "" if eager else ' loading="lazy"')

    def photos(self, items, cls="", eager=False):
        return '<div class="photos photos--%d%s">%s</div>' % (
            len(items), " " + cls if cls else "",
            "".join("<figure>%s</figure>" % self.img(n, a, eager=eager) for n, a in items))

    def mailto(self):
        m = G.MAILTO[self.lang]
        return "mailto:%s?subject=%s&amp;body=%s" % (G.SALES_EMAIL, quote(m["subject"]), quote(m["body"]))

    def cta(self, sub, title=None, extra=None, dark=False):
        self.cta_count += 1
        out = ['<div class="cta-wrap%s">' % (" cta-wrap--dark" if dark else "")]
        out.append('<a class="cta" href="%s"><span class="cta__title">%s</span><span class="cta__sub">%s</span></a>' % (
            self.mailto(), self.e(title or G.CTA_TITLE), self.e(sub)))
        out.append('<p class="cta-mail"><span>%s:</span> <a href="mailto:%s">%s</a></p>' % (self.e(UI["email_label"]), G.SALES_EMAIL, G.SALES_EMAIL))
        if extra:
            out.append('<p class="cta-extra">%s</p>' % self.e(extra))
        out.append("</div>")
        return "".join(out)

    def head(self, eyebrow, h2, sid, lead=None, level=2):
        out = ['<p class="eyebrow">%s</p>' % html.escape(eyebrow, quote=False),
               '<h%d id="%s-title">%s</h%d>' % (level, sid, self.lines(h2), level)]
        if lead:
            out.append('<p class="lead">%s</p>' % self.lines(lead))
        return "".join(out)

    def box(self, pair, cls=""):
        title, text = pair
        return '<div class="box%s"><h3>%s</h3><p>%s</p></div>' % (" " + cls if cls else "", self.e(title), self.e(text))

    def note(self, pair):
        return '<p class="note">%s</p>' % self.e(pair)

    def table(self, ths, rows, cls="", caption=None, stack=False):
        """rows: list of (cells, highlighted). cells are already-escaped HTML strings."""
        head = "".join('<th scope="col">%s</th>' % h for h in ths)
        body = []
        for cells, hi in rows:
            tds = []
            for n, c in enumerate(cells):
                label = ' data-label="%s"' % html.escape(_strip(ths[n]), quote=True) if stack else ""
                tds.append(('<th scope="row"%s>%s</th>' if n == 0 else '<td%s>%s</td>') % (label, c))
            body.append('<tr%s>%s</tr>' % (' class="is-us"' if hi else "", "".join(tds)))
        cap = '<caption class="vh">%s</caption>' % caption if caption else ""
        return '<div class="tbl%s%s"><table>%s<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
            " " + cls if cls else "", " tbl--stack" if stack else "", cap, head, "".join(body))

    def cards(self, items, cls=""):
        out = ['<div class="cards cards--%d%s">' % (len(items), " " + cls if cls else "")]
        for name, alt, title, text in items:
            out.append('<article class="card"><figure>%s</figure><h3>%s</h3><p>%s</p></article>' % (
                self.img(name, alt), self.e(title), self.e(text)))
        out.append("</div>")
        return "".join(out)

    def steps(self, items):
        out = ['<ol class="steps">']
        for num, name, title, text in items:
            alt = ("", "")
            out.append('<li class="step"><figure>%s</figure><div><p class="step__n">%s</p><h3>%s</h3><p>%s</p></div></li>' % (
                self.img(name, alt), num, self.e(title), self.e(text)))
        out.append("</ol>")
        return "".join(out)

    def section(self, sid, body, cls=""):
        return '<section class="sec%s" id="%s" aria-labelledby="%s-title"><div class="wrap">%s</div></section>' % (
            " " + cls if cls else "", sid, sid, body)

    # -- sections -----------------------------------------------------------
    def s_hero(self):
        H = G.HERO
        stats = "".join('<li><span class="stat__n">%s</span><span class="stat__l">%s</span></li>' % (self.e(n), self.e(l)) for n, l in H["stats"])
        body = ('<p class="banner">%s</p>'
                '<div class="hero__grid"><div class="hero__copy"><h1 id="top-title">%s</h1><p class="hero__sub">%s</p>'
                '<ul class="stats">%s</ul>%s<p class="hero__after">%s</p></div>%s</div>') % (
            self.e(H["banner"]), self.lines(H["h1"]), self.e(H["sub"]), stats,
            self.cta(G.CTA_SUB_A, dark=True), self.e(H["after"]), self.photos(H["images"], "hero__photos", eager=True))
        return self.section("top", body, "sec--navy hero")

    def s_start(self):
        S = G.START
        send = "".join('<li><h4><span>%s</span> %s</h4>%s</li>' % (en[0], html.escape((en, ja)[self.i][1], quote=False), self.paras(txt))
                       for en, ja, txt in S["send"])
        body = (self.head(S["eyebrow"], S["h2"], "start", S["lead"]) +
                '<div class="formula"><h3>%s</h3><p class="formula__f">%s</p>%s</div>' % (
                    self.e(S["box_title"]), self.e(S["box_formula"]), self.paras(S["box_text"])) +
                '<h3 class="sub">%s</h3><ol class="send">%s</ol>' % (self.e(S["send_title"]), send) +
                self.cta(S["cta_sub"], title=S["cta_title"], dark=True) +
                '<div class="after">%s</div>' % self.paras(S["after"]))
        return self.section("start", body, "sec--navy")

    def s_model1(self):
        M = G.MODEL1
        prices = "".join('<div class="price"><p class="price__l">%s</p><p class="price__v">%s</p><p class="price__s">%s</p></div>' % (
            self.e(l), v, self.e(s)) for l, v, s in M["prices"])
        rows = [([self.e(l), v], hi) for l, v, hi in M["rows"]]
        totals = "".join('<div class="total%s"><p class="total__l">%s</p><p class="total__v">%s</p></div>' % (
            " total--gp" if n else "", self.e(l), v) for n, (l, v) in enumerate(M["totals"]))
        body = (self.head(M["eyebrow"], M["h2"], "cost-model", M["lead"]) +
                '<div class="split"><div>' + self.photos(M["images"]) +
                '<div class="vehicle"><p class="vehicle__n">%s</p><p class="vehicle__s">%s</p></div>' % (M["vehicle"], M["vehicle_sub"]) +
                '<div class="prices">%s</div></div><div>' % prices +
                self.table([self.e(M["th"][0]), self.e(M["th"][1])], rows, "tbl--num") +
                '<div class="totals">%s</div></div></div>' % totals +
                self.note(M["note"]) + self.cta(G.CTA_SUB_B))
        return self.section("cost-model", body)

    def s_model2(self):
        M = G.MODEL2
        rows = []
        for c in M["cars"]:
            rows.append(([
                '<span class="car">%s</span><span class="spec">%s</span>' % (c["name"], c["spec"]),
                '%s<span class="spec">%s %s</span>' % (c["jp"], self.e(M["domestic_total"]), c["jp_total"]),
                c["uk"], c["cost"], _neg(c["gp0"]), _neg(c["gp10"])], False))
        bars = []
        for c in M["cars"]:
            pc = lambda v: "%.1f" % (100.0 * v / G.BAR_SCALE)
            bars.append(
                '<div class="barcard"><h3>%s</h3><p class="barcard__b">%s</p>'
                '<dl class="bars">'
                '<div><dt>%s</dt><dd><span class="bar" aria-hidden="true"><i class="bar__cost" style="width:%s%%"></i></span><b>%s</b></dd></div>'
                '<div><dt>%s</dt><dd><span class="bar" aria-hidden="true"><i class="bar__net" style="width:%s%%"></i></span><b>%s</b></dd></div>'
                '</dl></div>' % (c["name"], self.e(c["basis"]), self.e(M["bar_cost"]), pc(c["cost_v"]), c["cost"],
                                 self.e(M["bar_net"]), pc(c["net_v"]), c["net"]))
        body = (self.head(M["eyebrow"], M["h2"], "cost-model-2") +
                self.table([self.e(h) for h in M["th"]], rows, "tbl--num", stack=True) +
                '<div class="barcards">%s</div>' % "".join(bars) +
                self.note(M["note"]) + self.note(M["note2"]) + self.cta(G.CTA_SUB_B))
        return self.section("cost-model-2", body, "sec--cream")

    def s_cepa(self):
        C = G.CEPA
        r = C["rates"]
        rates = ('<div class="rates"><div class="rate"><p class="rate__l">%s</p><p class="rate__v">%s</p></div>'
                 '<span class="rates__arrow" aria-hidden="true">→</span>'
                 '<div class="rate rate--gold"><p class="rate__l">%s</p><p class="rate__v">%s</p></div></div>') % (
            self.e(r[0][0]), r[0][1], self.e(r[1][0]), r[1][1])
        rows = [([a, b, c], False) for a, b, c in C["rows"]]
        body = (self.head(C["eyebrow"], C["h2"], "cepa") + self.photos(C["images"]) +
                '<div class="split"><div>' + rates + self.note(C["rate_note"]) + self.box(C["box1"]) + '</div><div>' +
                self.table([self.e(h) for h in C["th"]], rows, "tbl--num") + self.box(C["box2"]) + '</div></div>' +
                self.note(C["note"]) + self.cta(G.CTA_SUB_B))
        return self.section("cepa", body)

    def s_pricing(self):
        P = G.PRICING
        p = P["panel"]
        panel = ('<div class="fee"><p class="fee__of">%s</p><p class="fee__v">%s</p><p class="fee__min">%s</p><p class="fee__w">%s</p></div>'
                 % (self.e(p[0]), p[1], self.e(p[2]), self.e(p[3])))
        rows = [([a, b], False) for a, b in P["rows"]]
        body = (self.head(P["eyebrow"], P["h2"], "pricing") +
                '<div class="split"><div>' + panel + '</div><div>' +
                self.table([self.e(h) for h in P["th"]], rows, "tbl--num") + '</div></div>' +
                self.cards(P["cards"]) + self.note(P["note"]) +
                self.cta(G.CTA_SUB_A, extra=G.KEEP_SUPPLIERS))
        return self.section("pricing", body, "sec--cream")

    def s_price_cmp(self):
        P = G.PRICE_CMP
        rows = [([html.escape(n), self.e(f), self.e(b)], hi) for n, f, b, hi in P["rows"]]
        rows2 = [([html.escape(n), self.e(f)], hi) for n, f, hi in P["rows2"]]
        body = (self.head(P["eyebrow"], P["h2"], "price-comparison") +
                self.table([self.e(h) for h in P["th"]], rows, stack=True) + self.note(P["note"]) +
                '<h3 class="sub">%s</h3>' % self.e(P["h3"]) +
                self.table([self.e(h) for h in P["th2"]], rows2) + self.note(P["note2"]) +
                self.box(P["box"]) + self.cta(G.CTA_SUB_B))
        return self.section("price-comparison", body)

    def s_service_cmp(self):
        S = G.SERVICE_CMP
        rows = [([html.escape(n)] + [self.e(c) for c in cells], hi) for n, cells, hi in S["rows"]]
        body = (self.head(S["eyebrow"], S["h2"], "service-comparison", S["lead"]) + self.photos(S["images"]) +
                self.table([self.e(h) for h in S["th"]], rows, "tbl--svc", stack=True) + self.note(S["note"]) +
                self.box(S["box"]) + self.cta(G.CTA_SUB_A, extra=G.KEEP_SUPPLIERS))
        return self.section("service-comparison", body, "sec--cream")

    def s_why(self):
        W = G.WHY
        body = (self.head(W["eyebrow"], W["h2"], "why", W["lead"]) + self.cards(W["cards"]) +
                self.box(W["box"]) + self.cta(G.CTA_SUB_A, extra=G.KEEP_SUPPLIERS))
        return self.section("why", body)

    def s_sourcing(self):
        S = G.SOURCING
        rows = [([self.e(a), self.e(b)], False) for a, b in S["rows"]]
        body = (self.head(S["eyebrow"], S["h2"], "sourcing", S["lead"]) + self.cards(S["cards"]) +
                self.box(S["box"]) + self.table([self.e(h) for h in S["th"]], rows) + self.note(S["note"]))
        return self.section("sourcing", body, "sec--cream")

    def s_japan_steps(self):
        J = G.JAPAN_STEPS
        body = (self.head(J["eyebrow"], J["h2"], "japan-steps") +
                '<p class="scopebar"><b>%s</b><span>%s</span></p>' % (self.e(J["bar"][0]), self.e(J["bar"][1])) +
                self.steps(J["steps"]) + self.note(J["note"]))
        return self.section("japan-steps", body)

    def s_local(self):
        L = G.LOCAL
        hn, ha, ht, hx = L["handover"]
        body = (self.head(L["eyebrow"], L["h2"], "local", L["lead"]) + self.cards(L["cards"]) +
                '<div class="handover"><figure>%s</figure><div><h3>%s</h3><p>%s</p></div></div>' % (self.img(hn, ha), self.e(ht), self.e(hx)) +
                self.cards(L["cards2"]) + self.note(L["note"]))
        return self.section("local", body, "sec--cream")

    def s_uk_steps(self):
        U = G.UK_STEPS
        ex = []
        for kind, name, text, link, url in U["examples"]:
            ex.append('<article class="example"><p class="example__k">%s</p><h4>%s</h4><p>%s</p>'
                      '<p class="example__l"><a href="%s" target="_blank" rel="noopener noreferrer">%s<span class="vh"> (%s)</span></a></p></article>' % (
                          self.e(kind), html.escape(name), self.e(text), html.escape(url, quote=True), self.e(link), self.e(UI["external"])))
        body = (self.head(U["eyebrow"], U["h2"], "uk-steps", U["lead"]) + self.steps(U["steps"]) +
                '<h3 class="sub">%s</h3><div class="examples">%s</div>' % (self.e(U["h3"]), "".join(ex)) +
                self.note(U["note"]) + self.cta(G.CTA_SUB_B))
        return self.section("uk-steps", body)

    def s_prep(self):
        P = G.PREP
        body = (self.head(P["eyebrow"], P["h2"], "preparation") + self.photos(P["images"]) +
                self.cards(P["cards"], "cards--compact") + self.box(P["box"]) + self.note(P["note"]))
        return self.section("preparation", body, "sec--cream")

    def s_report(self):
        R = G.REPORT
        rows = [([self.e(a), self.e(b)], False) for a, b in R["rows"]]
        ba = ('<div class="ba"><figure>%s<figcaption><b>%s</b> %s</figcaption></figure>'
              '<figure>%s<figcaption><b>%s</b> %s</figcaption></figure></div>') % (
            self.img(*R["before"]), self.e(UI["before"]), self.e(UI["illustrative"]),
            self.img(*R["after"]), self.e(UI["after"]), self.e(UI["illustrative"]))
        body = (self.head(R["eyebrow"], R["h2"], "report", R["lead"]) + ba +
                '<div class="sheet"><p class="sheet__s">%s</p><h3>%s</h3>%s</div>' % (
                    R["sample"], R["title"], self.table([self.e(h) for h in R["th"]], rows)) +
                self.box(R["box"]) + self.note(R["note"]) + self.cta(G.CTA_SUB_B))
        return self.section("report", body)

    def s_shipping(self):
        S = G.SHIPPING
        rows = [([html.escape(a), self.e(b)], False) for a, b in S["rows"]]
        rows2 = [([self.e(a), self.e(b)], False) for a, b in S["rows2"]]
        body = (self.head(S["eyebrow"], S["h2"], "shipping") + self.cards(S["cards"]) + self.box(S["box"]) +
                '<div class="split"><div>' + self.table([self.e(h) for h in S["th"]], rows) + '</div><div>' +
                '<h3 class="sub sub--tight">%s</h3>' % self.e(S["h3"]) +
                self.table([self.e(h) for h in S["th2"]], rows2) + '</div></div>' + self.note(S["note"]))
        return self.section("shipping", body, "sec--cream")

    def rep_photo(self):
        return self.img(None, G.ABOUT["rep_alt"], src="assets/img/representative.jpg")

    def s_about(self):
        A = G.ABOUT
        rows = [([self.e(a), self.e(b)], False) for a, b in A["rows"]]
        body = (self.head(A["eyebrow"], A["h2"], "about") +
                '<div class="rep"><figure class="rep__photo">%s</figure><div><p class="eyebrow">%s</p><h3 class="rep__name">%s</h3>%s%s</div></div>' % (
                    self.rep_photo(), A["rep_label"], self.e(A["rep_name"]), self.paras(A["rep_text"]), self.box(A["box"])) +
                self.table([self.e(h) for h in A["th"]], rows) + self.photos(A["images"]) +
                self.cards(A["cards"]) + self.note(A["note"]))
        return self.section("about", body)

    def s_story(self):
        S = G.STORY
        body = (self.head(S["eyebrow"], S["h2"], "story", S["lead"]) +
                '<div class="rep rep--story"><figure class="rep__photo">%s</figure><div><h3 class="rep__name">%s</h3>%s</div></div>' % (
                    self.rep_photo(), self.e(S["rep_name"]), self.paras(S["rep_text"])) +
                '<div class="message"><h3>%s</h3>%s<p class="message__sign">%s</p></div>' % (
                    self.e(S["msg_title"]), self.paras(S["msg"]), self.e(S["sign"])))
        return self.section("story", body, "sec--cream")

    def s_faq(self):
        out = ['<p class="eyebrow">FREQUENTLY ASKED QUESTIONS</p><h2 id="faq-title">%s</h2>' % self.e(UI["faq_h2"])]
        n = 0
        for grp in G.FAQ:
            out.append('<div class="faq" id="%s"><p class="eyebrow eyebrow--sm">%s</p><h3>%s</h3>' % (
                grp["id"], html.escape(grp["eyebrow"], quote=False), self.e(grp["h3"])))
            if grp["id"] == "faq-dealer":
                out.append(self.photos(G.FAQ_DEALER_IMAGES))
            for q, a in grp["qa"]:
                n += 1
                out.append('<details><summary><span>%s</span></summary><p>%s</p></details>' % (self.e(q), self.e(a)))
            out.append("</div>")
        self.faq_count = n
        return self.section("faq", "".join(out))

    def s_quote(self):
        Q = G.QUOTE
        send = "".join('<li><h4>%s</h4><p>%s</p></li>' % (self.e(a), self.e(b)) for a, b in Q["send"])
        body = (self.head(Q["eyebrow"], Q["h2"], "quote", Q["lead"]) +
                '<div class="split split--quote"><div>' + self.photos(Q["images"]) + self.box(Q["box"], "box--navy") + '</div><div>' +
                '<p class="eyebrow eyebrow--sm">%s</p><h3 class="sub sub--tight">%s</h3><ul class="send send--list">%s</ul>' % (
                    Q["send_label"], self.e(Q["send_title"]), send) +
                '<p class="other">%s</p></div></div>' % self.e(Q["other"]) +
                self.cta(G.CTA_SUB_A, dark=True) +
                '<div class="after"><p>%s</p><p>%s</p><p><a href="../">%s — %s</a></p></div>' % (
                    self.e(Q["only"]), self.e(Q["reply"]), self.e(Q["visit"]), G.SITE_HOST))
        return self.section("quote", body, "sec--navy")

    def s_sources(self):
        S = G.SOURCES

        def refs(items):
            return '<ol class="refs">%s</ol>' % "".join(
                '<li><b>%s</b><span>%s<br><a href="%s" target="_blank" rel="noopener noreferrer nofollow">%s</a></span></li>' % (
                    k, html.escape(tx, quote=False), html.escape(u, quote=True), html.escape(u, quote=False)) for k, tx, u in items)
        body = (self.head(S["eyebrow"], S["h2"], "sources") +
                '<h3 class="sub sub--tight">%s</h3>' % self.e(S["refs_label"][0]) + refs(S["refs1"]) +
                '<h3 class="sub">%s</h3>' % self.e(S["refs_label"][1]) + refs(S["refs2"]) +
                self.note(S["note"]) + self.box(S["box"]) + self.note(S["images_note"]) +
                '<div class="pdfs" id="download"><h3>%s</h3><p>%s</p><ul>'
                '<li><a href="%s%s" download>%s</a></li><li><a href="%s%s" download>%s</a></li></ul></div>' % (
                    self.e(UI["pdf_h2"]), self.e(UI["pdf_text"]),
                    self.base, PDF["en"], self.e(UI["pdf_en"]), self.base, PDF["ja"], self.e(UI["pdf_ja"])))
        return self.section("sources", body, "sec--sources")

    # -- page ---------------------------------------------------------------
    def lang_switch(self):
        other_href = "../ja/dealer-guide/" if self.lang == "en" else "../../dealer-guide/"
        en = ('<a href="%s" lang="en-GB" hreflang="en-GB" data-lang-link>English</a>' % other_href) if self.lang == "ja" else \
             '<a href="./" lang="en-GB" hreflang="en-GB" aria-current="true">English</a>'
        ja = ('<a href="%s" lang="ja" hreflang="ja" data-lang-link>日本語</a>' % other_href) if self.lang == "en" else \
             '<a href="./" lang="ja" hreflang="ja" aria-current="true">日本語</a>'
        return '<nav class="lang" aria-label="%s / %s">%s<span aria-hidden="true">|</span>%s</nav>' % (
            UI["lang_label"][0], UI["lang_label"][1], en, ja)

    def page(self):
        url = {k: self.origin + "/" + v for k, v in self.path.items()}
        sections = [self.s_hero(), self.s_start(), self.s_model1(), self.s_model2(), self.s_cepa(), self.s_pricing(),
                    self.s_price_cmp(), self.s_service_cmp(), self.s_why(), self.s_sourcing(), self.s_japan_steps(),
                    self.s_local(), self.s_uk_steps(), self.s_prep(), self.s_report(), self.s_shipping(),
                    self.s_about(), self.s_story(), self.s_faq(), self.s_quote(), self.s_sources()]
        nav = "".join('<li><a href="%s"%s>%s</a></li>' % (href or "./", ' aria-current="page"' if href is None else "", self.e(label))
                      for label, href in UI["nav"])
        toc = "".join('<li><a href="#%s">%s</a></li>' % (sid, self.e(label)) for sid, label in UI["toc"])
        foot = "".join('<li><a href="%s">%s</a></li>' % (href, self.e(label)) for label, href in UI["foot_links"])
        html_lang = "en-GB" if self.lang == "en" else "ja"
        return """<!doctype html>
<html lang="{lang}" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{self_url}">
  <link rel="alternate" hreflang="en-GB" href="{en_url}">
  <link rel="alternate" hreflang="ja" href="{ja_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Samurai Auto Export">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{self_url}">
  <meta property="og:image" content="{origin}/assets/img/guide/alphard-forecourt.jpg">
  <meta property="og:locale" content="{og_locale}">
  <meta name="theme-color" content="#142638">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23fff'/%3E%3Cg stroke='%23f07832' stroke-width='3.4' stroke-linecap='square' fill='none'%3E%3Cpath d='M16 4v24M6 4l10 12L26 4M6 28l10-12 10 12'/%3E%3C/g%3E%3C/svg%3E">
  <link rel="stylesheet" href="{base}css/guide.css">
</head>
<body>
<!-- Generated by tools/build_site.py from tools/guide_content.py — do not edit by hand. -->
<a class="skip" href="#main">{skip}</a>
<header class="gh" id="gh">
  <div class="gh__in">
    <a class="gh__brand" href="../" aria-label="Samurai Auto Export — {home}">SAMURAI <span>AUTO EXPORT</span></a>
    <nav class="gh__nav" id="ghNav" aria-label="{nav_label}"><ul>{nav}</ul></nav>
    {lang_switch}
    <button class="gh__toggle" id="ghToggle" type="button" aria-label="{menu}" aria-expanded="false" aria-controls="ghNav"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
{first}
<nav class="toc" aria-label="{toc_label}"><div class="wrap"><ul>{toc}</ul></div></nav>
{rest}
</main>
<footer class="gf">
  <div class="wrap">
    <p class="gf__brand">SAMURAI <span>AUTO EXPORT</span></p>
    <p class="gf__line">{foot_line}</p>
    <p class="gf__mail"><a href="mailto:{mail}">{mail}</a> · <a href="../">{host}</a></p>
    <nav aria-label="{foot_nav_label}"><ul class="gf__nav">{foot}<li><a href="#top">{top}</a></li></ul></nav>
  </div>
</footer>
<script src="{base}js/guide.js" defer></script>
</body>
</html>
""".format(lang=html_lang, title=self.e(UI["title"]), desc=html.escape(UI["description"][self.i], quote=True),
           self_url=url[self.lang], en_url=url["en"], ja_url=url["ja"], origin=self.origin,
           og_locale="en_GB" if self.lang == "en" else "ja_JP", base=self.base, skip=self.e(UI["skip"]),
           home=self.e(UI["nav"][0][0]), menu=self.e(UI["menu"]), nav_label=self.e(UI["nav_label"]), nav=nav,
           lang_switch=self.lang_switch(), first=sections[0], toc_label=self.e(UI["toc_label"]), toc=toc,
           rest="\n".join(sections[1:]), foot_line=self.e(G.FOOT_LINE), mail=G.SALES_EMAIL, host=G.SITE_HOST,
           foot_nav_label=self.e(UI["foot_nav_label"]), foot=foot, top=self.e(UI["top"]))


def _strip(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def _neg(v):
    return '<span class="neg">%s</span>' % v if v.startswith("−") else v


def build(origin):
    """Write both language versions; return a small report for the caller."""
    report = {}
    for lang, rel in (("en", "dealer-guide/index.html"), ("ja", "ja/dealer-guide/index.html")):
        r = Renderer(lang, origin)
        out = r.page()
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(out)
        report[lang] = {"file": rel, "faq": r.faq_count, "cta": r.cta_count, "bytes": len(out.encode("utf-8"))}
    return report
