# -*- coding: utf-8 -*-
"""Dealer Guide — the single source for both language versions.

Every text is an (en-GB, ja) pair taken from the approved 26-page guide;
every figure appears once and is shared by both languages. tools/build_site.py
renders this into dealer-guide/index.html and ja/dealer-guide/index.html.
Do not change figures, conditions or sources here without approval.
"""

GUIDE_DATE = ("2 December 2026", "2 Dec 2026")
SALES_EMAIL = "sales@samuraiautoexport.net"
SITE_HOST = "samuraiautoexport.net"

# --- calls to action -------------------------------------------------------
CTA_TITLE = ("Request a quote now by email", "今すぐメールで見積もり相談する")
CTA_SUB_A = ("Send a model or vehicle URL. An enquiry is not a purchase order.", "車種またはURLから相談。購入注文ではありません。")
CTA_SUB_B = ("Send a model or vehicle URL. An enquiry is not a purchase order.", "車種または車両URLから。買付を決めるのは貴社です。")
KEEP_SUPPLIERS = ("Keep your existing suppliers.", "今の仕入先を変える必要はありません。")

MAILTO = {
    "en": {
        "subject": "Quote request – [model or vehicle URL]",
        "body": "Company and contact name:\nPreferred make, model and year:\nBudget (if known):\nMileage (if known):\nVehicle URL (optional):\n\nThis enquiry is not a purchase order.",
    },
    "ja": {
        "subject": "見積もり相談：［車種または車両URL］",
        "body": "会社名・ご担当者名：\n希望車種・年式：\nご予算（分かる範囲で）：\n走行距離（分かる範囲で）：\n気になる車両のURL（任意）：\n\n本メールは見積もりのご相談であり、購入注文ではありません。",
    },
}

# --- 01 hero ---------------------------------------------------------------
HERO = {
    "banner": ("Happy with your current profit margins? No need to read on.", "今の利益率に満足している方は、この先を読む必要はありません。"),
    "h1": (["Keep your suppliers.", "Rethink your margin on the next car."], ["仕入先を変えずに、", "次の1台の粗利を見直す。"]),
    "sub": ("Japan-side sourcing, inspection, preparation and export arrangements for UK motor dealers.", "英国中古車販売店専門。日本国内での車両調達・点検・商品化・輸出手配。"),
    "stats": [
        (("B2B", "B2B"), ("For UK motor dealers", "英国中古車販売店向け")),
        (("10%", "10%"), ("Minimum £500 per vehicle", "手数料・最低£500／台")),
        (("0%", "0%"), ("Preferential car duty, where eligible", "対象乗用車の特恵関税・条件あり")),
        (("1 vehicle", "1台から"), ("Keep your existing suppliers", "既存仕入先と併用可能")),
    ],
    "after": ("Compare just one car. An enquiry is not a purchase order.", "まずは1台だけ比較。お問い合わせは購入注文ではありません。"),
    "images": [("alphard-line", ("Toyota Alphard MPVs lined up on a forecourt", "展示場に並ぶトヨタ・アルファード")),
               ("vehicle-yard", ("A large vehicle yard near a port", "港に近い大規模な車両ヤード"))],
}

# --- 02 start with a single vehicle ---------------------------------------
START = {
    "eyebrow": "START WITH A SINGLE VEHICLE",
    "h2": (["Would you buy your next car", "without comparing the cost?"], ["比較しないまま、", "次の仕入れを決めますか？"]),
    "lead": (["Keep your existing suppliers.", "Compare just one vehicle from an additional sourcing route in Japan."],
             ["現在の仕入先はそのままで構いません。", "まずは日本側の選択肢を1台だけ比較してください。"]),
    "box_title": ("Look beyond the vehicle price: compare the total cost.", "見るべきなのは「車両価格」よりも、最終原価。"),
    "box_formula": ("Vehicle + preparation + logistics + insurance + taxes and UK costs", "車両 ＋ 整備 ＋ 物流 ＋ 保険 ＋ 税金・英国側費用"),
    "box_text": (["Compare the estimated total cost with UK resale prices before buying.", "After comparing, you decide whether to proceed."],
                 ["英国での販売価格と照らして、買付前に採算を検討。", "比較後、購入するかどうかは貴社が決めます。"]),
    "send_title": ("To start, send either of these.", "まずは、どちらか一つを送るだけ。"),
    "send": [
        (("01", "Preferred model and year"), ("01", "希望車種・年式"),
         (["For example, Alphard, 2013.", "Add budget and mileage if known."], ["例：Alphard、2013年式", "予算・走行距離は分かる範囲で。"])),
        (("02", "A vehicle listing URL"), ("02", "気になる車両URL"),
         (["Share a Japanese vehicle listing.", "Enquire even if the details are not yet decided."], ["日本の車両掲載ページを共有。", "条件が未定でもご相談いただけます。"])),
    ],
    "cta_title": ("Request a quote now by email", "今すぐメールで1台の見積もり相談する"),
    "cta_sub": ("Your email application opens. Send only what you know.", "メールが開きます。分かる範囲の情報だけで構いません。"),
    "after": (["There is no obligation to purchase.", "The next sections illustrate potential margins using public market prices."],
              ["問い合わせは購入義務を伴いません。", "次のセクションで公開価格を使った採算モデルをご紹介します。"]),
}

# --- 03 dealer cost model / 01 --------------------------------------------
MODEL1 = {
    "eyebrow": "DEALER COST MODEL / 01",
    "h2": ("An illustrative gross profit of £2,572 on one car.", "例えば、1台の参考粗利は£2,572。"),
    "lead": ("A public-market illustration, not an identical-vehicle quotation.", "車両条件が完全一致する見積ではなく、公開市場データによる参考モデルです。"),
    "images": [("alphard-forecourt", ("Toyota Alphard MPVs on a dealer forecourt", "販売店の展示場に並ぶアルファード")),
               ("dealer-forecourt", ("Used cars lined up outside a dealership", "販売店の前に並ぶ中古車"))],
    "vehicle": "TOYOTA ALPHARD 240S",
    "vehicle_sub": "2013 / 126,000 km (~78,300 mi)",
    "prices": [
        (("Japan advertised body price", "日本車両本体掲載価格"), "¥812,000", ("Domestic drive-away ¥998,000 (M1)", "国内支払総額 ¥998,000（M1）")),
        (("UK asking-price median", "英国掲載価格の中央値"), "£13,000", ("2.4 petrol, 60,000+ miles (M2)", "2.4L・60,000mile以上（M2）")),
    ],
    "th": (("Cost item (GBP)", "費目（GBP換算）"), ("Model amount", "参考額")),
    "rows": [
        (("Assumed purchase price (advertised body price)", "車両購入価格（本体掲載値を仮置き）"), "£3,867", False),
        (("Samurai fee", "Samurai手数料"), "£500", True),
        (("Japan / export costs", "国内・輸出費用"), "£405", False),
        (("Ocean freight + insurance", "海上運賃・保険"), "£1,993", False),
        (("UK port / clearance / transport etc.", "英国港湾・通関・搬送等"), "£697", False),
        (("UK preparation / registration allowance", "英国での整備・検査・登録等の予備枠"), "£800", False),
    ],
    "totals": [
        (("Cost at 0% duty, ex recoverable import VAT", "関税0%・輸入VAT除く原価"), "£8,262"),
        (("Illustrative GP after sales VAT", "販売VAT控除後の参考粗利"), "£2,572"),
    ],
    "note": ("Fixed illustrative FX £1=¥210. The advertised body price is used as an assumed purchase price, not the domestic drive-away figure. Other costs are historical model assumptions, not quotes. Assumes eligible 0% duty and full recoverability of import VAT. Sales price ÷ 1.2; before warranty, advertising, unexpected repairs, finance and corporation tax. See M1–M2.",
             "£1=¥210固定の比較モデル。掲載本体価格を購入価格と仮定し、国内支払総額は採用せず。費用は旧社内試算の仮定であり正式見積なし。0%適用と輸入VAT全額控除可能を仮定。販売額÷1.2、保証・広告・追加修理・在庫金融・法人税等の前。M1・M2参照。"),
}

# --- 04 dealer cost model / 02 --------------------------------------------
BAR_SCALE = 12000   # £ value that fills the bar track
MODEL2 = {
    "eyebrow": "DEALER COST MODEL / 02",
    "h2": ("Know which cars can make a profit – and which may not.", "利益が出る車・出ない車を見極める。"),
    "th": [("Vehicle / source", "車両・根拠"), ("Japan body price", "日本本体価格"), ("UK asking price", "英国価格"),
           ("Cost at 0%", "原価 0%"), ("GP at 0%", "粗利 0%"), ("GP at 10%", "粗利 10%")],
    "domestic_total": ("Domestic total", "国内総額"),
    "cars": [
        {"name": "TOYOTA ALPHARD 240S", "spec": "2013 / 126,000 km · M1 / M2", "jp": "¥812,000", "jp_total": "¥998,000",
         "uk": "£13,000", "cost": "£8,262", "gp0": "£2,572", "gp10": "£1,895",
         "basis": ("UK 2.4 petrol, 60,000+ mile median · M1 / M2", "英国2.4L・6万mile以上の中央値 · M1 / M2"), "cost_v": 8262, "net": "£10,833", "net_v": 10833},
        {"name": "NISSAN ELGRAND 250 HIGHWAY STAR", "spec": "2013 / 82,000 km · M3 / M4", "jp": "¥715,000", "jp_total": "¥902,000",
         "uk": "£9,000", "cost": "£7,800", "gp0": "−£300", "gp10": "−£930",
         "basis": ("UK 2013 all-variant median · M3 / M4", "英国2013年式全体の中央値 · M3 / M4"), "cost_v": 7800, "net": "£7,500", "net_v": 7500},
        {"name": "HONDA STEPWGN SPADA Z", "spec": "2014 / 102,000 km · M5 / M6", "jp": "¥988,000", "jp_total": "¥1,155,000",
         "uk": "£9,995", "cost": "£9,100", "gp0": "−£770", "gp10": "−£1,531",
         "basis": ("UK separate advert, 58,300 miles · M5 / M6", "英国別個体の掲載価格（58,300mile） · M5 / M6"), "cost_v": 9100, "net": "£8,329", "net_v": 8329},
    ],
    "bar_cost": ("Cost at 0%", "原価 0%"),
    "bar_net": ("Net sales assumption", "税抜想定売上"),
    "note": ("UK figures are separate adverts or medians, not matched specifications or achieved sale prices. Shared assumptions: Japan/export ¥85,000, freight/insurance ¥418,627, UK port/clearance/transport ¥146,300, preparation allowance £800. The 10% scenario uses a simplified customs base of vehicle, service fee, Japan/export and freight. Confirm the real customs value, VAT and charges with specialists. Cost/GP assumes recoverable import VAT. Rounded.",
             "英国価格は別車両の広告・中央値で、同一グレード・状態・走行距離とは限らず、成約価格ではありません。各モデル共通の仮定：国内輸出¥85,000、海上運賃・保険¥418,627、英国港湾・通関・配送¥146,300、商品化等£800。10%ケースは簡易関税評価額＝購入価格＋手数料＋国内輸出＋海上費用。実際の評価額・VAT・費用は専門家と確認。原価・粗利は輸入VAT全額控除可の前提。四捨五入。"),
    "note2": ("A vehicle can be loss-making once actual selling prices and costs are known. Use the model to assess a sensible maximum purchase price.",
              "現地での成約価格・追加費用次第で赤字にもなります。数字を根拠に買付上限を検討します。"),
}

# --- 05 UK–Japan CEPA ------------------------------------------------------
CEPA = {
    "eyebrow": "UK–JAPAN CEPA",
    "h2": ("Check 0% duty eligibility before buying.", "関税0%の適用条件を、仕入れ前に確認。"),
    "images": [("vehicle-yard", ("Vehicles waiting in a port yard", "港のヤードで待機する車両")),
               ("roro-vessel", ("A roll-on/roll-off vessel at the quay", "岸壁のRoRo船")),
               ("uk-transporter", ("A car transporter outside a UK dealership", "英国の販売店前の車両輸送車"))],
    "rates": [(("Standard reference duty", "従来の基準税率"), "10%"), (("Eligible preferential duty", "対象乗用車の特恵関税"), "0%")],
    "rate_note": ("Phase-out schedule for eligible passenger cars from February 2026 (G6). Export from Japan alone does not establish eligibility.",
                  "2026年2月の対象乗用車関税撤廃スケジュール（G6）。日本から輸出しただけでは適用されません。"),
    "box1": (("Origin and a valid preference claim are essential", "原産地・特恵申請が必要です"),
             ("Check classification and product-specific origin rules, and confirm the evidence for the claim (such as an exporter’s origin statement or importer’s knowledge) with your broker.",
              "車両の分類・原産地規則を確認し、輸出者による原産地申告または輸入者の知識等の適用根拠を英国通関業者と確認します。")),
    "th": [("Illustrative customs value", "関税評価額の例"), ("10%", "10%"), ("0%", "0%")],
    "rows": [("£5,000", "£500", "£0"), ("£10,000", "£1,000", "£0"), ("£15,000", "£1,500", "£0")],
    "box2": (("Import VAT is separate", "輸入VATは別途"),
             ("Even where the standard 20% VAT rate applies, accounting, tax base and recovery must be checked separately. Directly imported cars generally do not qualify for the second-hand margin scheme.",
              "英国の通常税率20%を前提とする場合でも、申告・課税標準・控除可否は別途確認が必要です。直接輸入中古車は原則として通常のVAT処理となり、マージンスキームの適用を前提にしません。")),
    "note": ("Sources G3, G5–G7. Actual treatment depends on the vehicle, origin evidence and dealer’s tax position.", "出典 G3・G5–G7。車種・原産性・英国側の税務状況によって異なります。"),
}

# --- 06 our pricing --------------------------------------------------------
PRICING = {
    "eyebrow": "OUR PRICING",
    "h2": ("A 10% fee. Minimum £500 per vehicle.", "手数料は10%。最低£500／台。"),
    "panel": [("Of the vehicle purchase price", "車両購入価格に対して"), "10%", ("Minimum £500 per vehicle", "最低 £500／台"), ("Whichever is higher", "10％または£500のいずれか高い金額")],
    "th": [("Vehicle purchase price", "車両購入価格"), ("Samurai fee", "Samurai手数料")],
    "rows": [("£3,000", "£500"), ("£5,000", "£500"), ("£7,500", "£750"), ("£10,000", "£1,000"), ("£15,000", "£1,500")],
    "cards": [
        ("purchase-support", ("Two people agreeing a vehicle purchase outside a workshop", "工場の前で車両の購入を確認する二人"),
         ("Sourcing and purchase support", "仕入・買付サポート"), ("Brief, candidate and purchase approval", "条件・候補・購入承認")),
        ("paperwork", ("Vehicle paperwork and photographs on a desk", "机に置かれた車両の書類と写真"),
         ("Arrangements and reporting", "手配・報告"), ("Preparation coordination, export and documentary handover", "点検整備の調整・輸出・書類引継ぎ")),
    ],
    "note": ("Vehicle, actual preparation/inspection work, auction-related third-party costs, domestic transport, export, freight, insurance, taxes and UK port, clearance, testing, registration and delivery charges are separate. Tax, currency and invoicing terms are specified in each quotation.",
             "車両代・点検整備の実作業・オークション関連の実費・国内陸送・輸出・運賃・保険・税金・英国の港湾・通関・検査・登録・配送費用等は別途。税・通貨換算・請求条件は個別見積で明示します。"),
}

# --- 07 price comparison ---------------------------------------------------
PRICE_CMP = {
    "eyebrow": "PRICE COMPARISON",
    "h2": ("Compare the same vehicle on the same terms.", "同じ車両・条件で、仕入原価を比較。"),
    "th": [("Provider", "事業者"), ("Published service fees", "公開料金体系"), ("Basis / scope", "分母・条件")],
    "rows": [
        ("Samurai Auto Export", ("10%, min £500/car", "10%・最低£500／台"), ("Purchase price; Japan-side scope", "車両購入価格、日本側手配"), True),
        ("C6 Imports", ("£750 / £1,000 / £1,250–1,500", "£750 / £1,000 / £1,250–1,500"), ("By plan; third-party costs separate", "プラン別。第三者費用別"), False),
        ("JPN", ("£550–£6,000 incl. VAT; POA above", "£550–£6,000 incl. VAT; POA above"), ("Vehicle price including shipping from Japan", "日本からの送料を含む車両価格帯"), False),
        ("Autoselecta", ("£1,500 / £2,000 / £3,000 + 5.5%", "£1,500 / £2,000 / £3,000 + 5.5%"), ("Hammer-price bands; auction fee 5.5%; MOT test and registration in service", "落札価格帯、競売費用5.5%。UK MOT・登録等を含むサービス"), False),
        ("Jap Imports UK", ("£799+ VAT; Japan agent ¥130,000+", "£799+ VAT; Japan agent ¥130,000+"), ("Price bands; separate Japan-agent schedule", "車両価格帯、代理人費用は別体系"), False),
        ("Coggy Cars", ("8%, min £600", "8%, min £600"), ("Estimated landed cost; VAT extra if applicable", "着地原価、VAT適用時は別"), False),
        ("Daizawa Garage", ("£500 / £750 / £1,000 + Japan agent", "£500 / £750 / £1,000 + Japan agent"), ("Hammer-price service fee; Japan-agent fee based on maximum bid", "落札額で基本料、上限入札額で日本代理人費"), False),
    ],
    "note": ("Public provider-page information retrieved 30 November 2026 JST (C1–C6). This compares pricing structures, not equivalent total prices. Some are retail terms; individual trade rates have not been obtained.",
             "2026年11月30日JST、取得できた公式掲載本文（C1–C6）。料金体系の比較であり、同一範囲の総費用比較ではありません。公開の小売向け条件を含み、B2B個別レートは未取得。"),
    "h3": ("Fee illustration at ¥1.5 million vehicle price", "車両価格150万円の場合の料金例"),
    "th2": [("Provider", "事業者"), ("Calculable published components", "公表料金から計算できる費目")],
    "rows2": [
        ("Samurai Auto Export", ("£714 (¥150,000)", "£714 (¥150,000)"), True),
        ("C6 Imports", ("£750 (Source + Ship)", "£750 (Source + Ship)"), False),
        ("JPN", ("Cannot fix without shipping-inclusive price", "送料込価格帯のため確定不可"), False),
        ("Autoselecta", ("£1,500 + £393 auction fee", "£1,500 + 競売費用 £393"), False),
        ("Jap Imports UK", ("£995 + VAT + ¥130,000 (~£619)", "£995 + VAT + ¥130,000 (~£619)"), False),
        ("Coggy Cars", ("Requires estimated landed cost", "着地原価が必要"), False),
        ("Daizawa Garage", ("£1,000 + ¥115,000 (~£548), assuming max bid ¥1.5m", "£1,000 + ¥115,000 (~£548) ※MAX BIDも150万円"), False),
    ],
    "note2": ("Fixed illustrative FX £1=¥210, rounded. Published components only; VAT, scope, preparation, disbursements and taxes differ. Not a total-cost comparison or ranking.",
              "固定比較為替 £1=¥210、四捨五入。公表費目のみ。VAT、サービス範囲、整備、実費、税金等が同一ではなく、総額比較・優劣の順位ではありません。"),
    "box": (("Request a like-for-like quotation", "同一車両条件で見積をご提案"),
            ("Compare the same vehicle, preparation scope, ports, transport and tax assumptions through a specific quote.", "車両・整備内容・港・輸送条件・税の前提をそろえ、実際の原価を比較します。")),
}

# --- 08 service comparison -------------------------------------------------
SERVICE_CMP = {
    "eyebrow": "SERVICE COMPARISON",
    "h2": ("Compare service coverage, not just fees.", "手数料だけでなく、サービス範囲で比較。"),
    "lead": ("Published service descriptions and plans, compared by function.", "公開プラン・各社の説明を機能別に整理。"),
    "images": [("auction-hall", ("A trade vehicle auction in progress", "開催中の業者オークション")),
               ("brake-check", ("A technician checking a brake disc", "ブレーキディスクを点検する整備士")),
               ("jp-transporter", ("A car transporter loaded with vehicles in Japan", "車両を積んだ日本の車両輸送車"))],
    "th": [("Provider", "事業者"), ("Japan sourcing / bid", "日本探索・入札"), ("Pre-purchase review", "購入前情報"),
           ("Japan preparation", "日本商品化"), ("Japan export", "日本輸出"), ("UK registration / processes", "英国登録・手続")],
    "rows": [
        ("Samurai Auto Export", [("Yes", "対応"), ("Records", "資料確認"), ("By approval", "承認制"), ("Arranged", "手配"), ("Customs/registration handover", "通関・登録会社へ引継ぎ")], True),
        ("C6 (Source + Ship / UK Registered)", [("Yes", "対応"), ("Inspection separate", "検査は別費用"), ("N/C", "未確認"), ("Yes", "対応"), ("Higher plan", "上位プラン")], False),
        ("JPN", [("Yes", "対応"), ("Enquire", "個別確認"), ("N/C", "未確認"), ("Yes", "対応"), ("UK prep plans", "英国Prepプラン")], False),
        ("Autoselecta", [("Auctions", "競売"), ("Records", "資料確認"), ("N/C", "未確認"), ("Yes", "対応"), ("MOT / registration", "MOT・登録")], False),
        ("Jap Imports UK", [("Yes", "対応"), ("Enquire", "個別確認"), ("N/C", "未確認"), ("Yes", "対応"), ("Itemised costs", "個別費用")], False),
        ("Coggy Cars", [("Yes", "対応"), ("Enquire", "個別確認"), ("N/C", "未確認"), ("Yes", "対応"), ("UK costs in estimate", "英国手続込試算")], False),
        ("Daizawa Garage", [("Auctions", "競売"), ("Records", "資料確認"), ("N/C", "未確認"), ("Yes", "対応"), ("UK prep / registration", "英国Prep・登録")], False),
    ],
    "note": ("Comparison of published coverage only. N/C means not confirmed, not unavailable. Roles, work, additional costs and trade terms vary. Sources C1–C6.",
             "公開情報で確認できた範囲の比較。未確認（N/C）は非対応を意味しません。各社の役割・実作業・追加費用・B2B専用条件は異なります。出典 C1–C6。"),
    "box": (("Samurai’s approach", "Samuraiの特徴"),
            ("We focus on post-purchase checks and item-by-item approval of preparation in Japan, with documents handed to your nominated UK customs, registration and transport companies.",
             "日本側代理人として、購入後の日本国内点検・整備を項目別に承認いただき、英国の通関・登録・配送会社へ書類と車両情報を引き継ぐ運用です。")),
}

# --- 09 why Samurai --------------------------------------------------------
WHY = {
    "eyebrow": "WHY SAMURAI?",
    "h2": ("Expand your sourcing without changing suppliers.", "仕入先を変えずに、日本側の機能を増やす。"),
    "lead": ("One Japan-side point of contact, working with local specialists.", "一つの取引窓口で、日本の専門家と連携。"),
    "cards": [
        ("yard-fuji", ("A vehicle yard with Mount Fuji in the distance", "遠くに富士山が見える車両ヤード"), ("Broader sourcing", "仕入先を広げる"), ("Dealer stock and trade auctions", "販売店・業者オークションを比較")),
        ("desk-estimates", ("Estimates and vehicle photographs on an office desk", "事務所の机に並ぶ見積書と車両写真"), ("Transparent costs", "仕入原価の透明性"), ("Itemised estimates", "費目別に見積を提示")),
        ("workshop-lift", ("A technician working under a vehicle on a lift", "リフトアップした車両の下で作業する整備士"), ("Preparation in Japan", "日本国内の商品化"), ("Post-purchase, approved work", "購入後の承認制整備")),
        ("brake-detail", ("A technician inspecting a brake assembly", "ブレーキを点検する整備士"), ("Documented preparation", "品質情報を残す"), ("Findings, work and images", "点検・施工・写真を報告")),
        ("roro-ramp", ("Vehicles being loaded onto a roll-on/roll-off vessel", "RoRo船に積み込まれる車両"), ("Japan-side export", "日本出港まで手配"), ("Domestic transport and shipping arrangements", "国内物流・輸出・船積み")),
        ("uk-transporter", ("A car transporter outside a UK dealership", "英国の販売店前の車両輸送車"), ("Use your UK network", "英国の体制を活用"), ("Documents for your nominated customs, registration and transport companies", "ご指定の通関・車両登録・配送会社へ書類を引継ぎ")),
    ],
    "box": (("Our role as your Japan-side agent", "代理人としての役割"),
            ("We arrange sourcing, preparation and export in Japan on your instructions. Japanese workshops and export specialists carry out their contracted work. Your UK customs, registration and transport contracts are separate.",
             "英国Dealerの承認を受け、日本側の仕入・商品化・輸出を手配します。整備・輸出は日本の専門業者が実施し、英国国内の通関・登録・配送は貴社が契約する英国の専門業者が担当します。")),
}

# --- 10 Japan sourcing network --------------------------------------------
SOURCING = {
    "eyebrow": "JAPAN SOURCING NETWORK",
    "h2": ("Compare price, condition and timing before buying.", "買う前に、価格・品質・納期を比べる。"),
    "lead": ("Compare available routes, condition, price and timing.", "調達ルートを限定せず、価格・状態・納期を比較します。"),
    "cards": [
        ("yard-fuji", ("A vehicle yard with Mount Fuji in the distance", "遠くに富士山が見える車両ヤード"), ("Trade auctions", "業者オークション"), ("Review available auction sheets, grades and market data.", "出品情報・評価票・落札相場を確認。")),
        ("dealer-forecourt", ("Used cars lined up outside a dealership", "販売店の前に並ぶ中古車"), ("Japanese dealer stock", "国内中古車販売店"), ("Check listings, terms and export suitability.", "掲載在庫・購入条件・輸出可否を確認。")),
    ],
    "box": (("Compare candidates before buying", "候補車両を比較してご提案"),
            ("Consider preparation, transport and tax as well as the vehicle price. The purchase decision remains yours.", "車両価格だけでなく、整備・輸送・税金等を含む概算費用も検討。最終購入判断は貴社です。")),
    "th": [("Review", "確認項目"), ("Before purchase", "購入前の確認")],
    "rows": [
        (("Vehicle details", "車両情報"), ("Year, model, specification and mileage", "年式・型式・仕様・走行距離")),
        (("Supplier records", "第三者資料"), ("Grade, repair history and reported condition", "評価点・修復歴・内外装・申告内容")),
        (("Purchase terms", "購入条件"), ("Price, costs, maximum bid and validity", "価格・費用・入札上限・有効期限")),
        (("Import suitability", "輸入適合"), ("Check UK import and registration requirements before purchase", "英国の輸入要件・登録可否を購入前に確認")),
    ],
    "note": ("Pre-purchase review relies on supplier information; physical inspection depends on availability. We arrange post-purchase checks. Auction grades are not a guarantee.",
             "購入前は仕入先資料に基づく確認。実車検査の可否は個別確認し、購入後に現車を確認します。評価票は品質保証ではありません。"),
}

# --- 11 nine steps on the Japan side --------------------------------------
JAPAN_STEPS = {
    "eyebrow": "HOW IT WORKS / JAPAN",
    "h2": ("We arrange nine steps on the Japan side.", "日本側の9工程は、私たちが手配。"),
    "bar": (("JAPAN SIDE", "JAPAN SIDE"), ("Our scope of arrangements", "弊社の手配範囲")),
    "steps": [
        ("01", "desk-estimates", ("Enquiry and brief", "お問い合わせ・条件確認"), ("Model, year, budget, mileage and quantity", "車種・年式・予算・走行距離・希望台数")),
        ("02", "auction-floor", ("Search and compare", "車両探索・候補比較"), ("Japanese dealer stock and trade auctions", "国内販売店・業者オークション")),
        ("03", "auction-sheets", ("Estimate and approval", "見積・購入承認"), ("Itemised estimate, terms and maximum bid", "費用明細・購入条件・MAX BID")),
        ("04", "forecourt-row", ("Funds and purchase", "資金確認・買付"), ("Arrange purchase or bidding after approval and funds check", "承認・資金確認後、買付・落札を手配")),
        ("05", "tyre-check", ("Inspect and propose work", "購入後点検・整備見積"), ("Inspect the vehicle and quote proposed work", "現車確認・必要な作業と費用を提示")),
        ("06", "polishing", ("Approved preparation", "承認済みの商品化"), ("Arrange approved work and follow-up checks", "項目別承認後、施工・再確認")),
        ("07", "report-desk", ("Preparation Report", "Preparation Report"), ("Provide findings, work records and images", "点検・施工・写真などの報告")),
        ("08", "transporter-truck", ("Domestic transport and export", "国内陸送・輸出手続"), ("Port transport, documents and Japanese customs", "輸出港への搬送・書類・日本側通関")),
        ("09", "roro-ramp", ("Loading and departure", "船積み・日本出港"), ("Share vessel details, shipping documents and ETA", "船舶情報・輸送書類・到着予定を共有")),
    ],
    "note": ("Nominate the UK customs and vehicle import or registration company before departure. Payment and paperwork may run in parallel.",
             "日本出港前に英国の通関業者・車両輸入代行会社と書類の引継ぎ先を確認します。前受・請求、書類準備は一部並行します。"),
}

# --- 12 local expertise ----------------------------------------------------
LOCAL = {
    "eyebrow": "LOCAL EXPERTISE",
    "h2": (["Japanese specialists in Japan.", "UK specialists in the UK."], ["日本では日本のプロが。", "英国では英国のプロが。"]),
    "lead": ("Local expertise at every stage, from sourcing to collection.", "それぞれの現場を熟知した専門家が、車両の調達からお受取りまでを支えます。"),
    "cards": [
        ("workshop-lift", ("A technician working under a vehicle on a lift in Japan", "日本の工場でリフトアップした車両を整備する整備士"), ("Japan", "日本国内"),
         ("Sourcing, post-purchase checks, preparation and Japan-side export arrangements.", "調達・購入後点検・商品化・日本側輸出手配。")),
        ("uk-workshop", ("A technician checking the engine bay of an imported MPV in the UK", "英国で輸入ミニバンのエンジンルームを点検する整備士"), ("United Kingdom", "英国国内"),
         ("A UK vehicle import company, or separate customs, testing/registration and vehicle transport companies, handles the UK stages.", "英国の自動車輸入代行会社または通関業者・車両検査／登録会社・車両輸送会社が担当。")),
    ],
    "handover": ("report-desk", ("Vehicle documents and photographs laid out for handover", "引継ぎ用に並べた車両書類と写真"),
                 ("A clear documentary handover", "必要な書類・情報を一式引継ぎ"),
                 ("We organise the bill of lading, purchase invoice, export certificate, required translations, available origin evidence, vehicle details and ETA for the agreed handover.",
                  "船荷証券（B/L）、購入Invoice、輸出証明書、必要な英訳・取得済み原産地資料、車両情報・ETAを、契約条件に応じて整理してお渡しします。")),
    "cards2": [
        ("uk-forecourt", ("Imported MPVs outside a UK workshop", "英国の工場前に並ぶ輸入ミニバン"), ("Already use UK customs and registration companies?", "英国の通関・登録業者を利用中の方"),
         ("Keep your current customs broker, registration company and vehicle transporter.", "現在の通関業者、車両登録代行会社、車両配送会社に必要な資料を引き継ぎます。")),
        ("desk-handover", ("Paperwork being prepared at an office desk", "事務所の机で準備中の書類"), ("New to importing from Japan?", "初めて日本から輸入する方"),
         ("Consider a vehicle import company that can handle port collection, clearance, testing, registration and delivery (see the next section).", "港から登録・配送までまとめて依頼できる自動車輸入代行会社を検討できます（次のセクションに実例）。")),
    ],
    "note": ("You contract directly with the UK customs, registration and transport companies and agree their charges. Samurai arranges the Japan-side work to departure and does not carry out UK domestic operations.",
             "英国の通関・登録・配送はDealerが各業者と直接契約し、費用・範囲を確認します。Samuraiは日本出港までを手配し、英国国内業務は直接実施しません。"),
}

# --- 13 UK-side process ----------------------------------------------------
UK_STEPS = {
    "eyebrow": "HOW IT WORKS / UK",
    "h2": ("Know who handles the UK-side process.", "英国到着後も、依頼先が分かる。"),
    "lead": ("Choose the customs, registration and transport companies before the vessel leaves Japan.", "日本出港前に通関・登録・配送の委託先を決めます。"),
    "steps": [
        ("10", "desk-estimates", ("Nominate your UK customs and registration companies", "通関・登録・配送の委託先を指定"),
         ("Choose an all-in import service or separate specialists; confirm the documents, destination port and fees.", "一括委託または個別委託を選び、必要書類・到着港・費用を確認。")),
        ("11", "roro-vessel", ("Vessel arrival and import declaration", "船舶到着・輸入通関"),
         ("The customs broker makes the import declaration and arranges duty and import VAT, where applicable (pre-arrival filing may be possible).", "通関業者が輸入申告・関税・輸入VAT等を処理（到着前申告も可）。")),
        ("12", "uk-workshop", ("NOVA and port release", "NOVA・搬出条件"),
         ("The importer must notify HMRC within the usual 14-day deadline. Confirm NOVA assistance, port charges and release conditions.", "輸入者がHMRCへのNOVA通知を原則14日以内に行い、通関・港湾費用等の搬出条件を満たす。代行可否は委託先と確認。")),
        ("13", "uk-transporter", ("Transport from the port", "港から指定先へ搬送"),
         ("A vehicle transporter collects the car from the port and delivers it to the nominated workshop or dealership.", "車両輸送会社が港から指定工場・Dealer店舗等へ搬送。")),
        ("14", "workshop-lift", ("Modifications and testing", "必要な仕様変更・検査"),
         ("A testing and registration company or workshop checks required modifications, MOT and IVA.", "車両検査・登録専門会社または整備工場が、必要な仕様変更・MOT・IVAを確認。")),
        ("15", "uk-forecourt", ("Registration and sale preparation", "DVLA登録・販売準備"),
         ("The registration company or dealer completes DVLA registration and checks vehicle tax and insurance.", "登録代行会社またはDealerがDVLA登録、車両税・保険を確認。")),
    ],
    "h3": ("Examples of UK companies you can appoint directly", "英国で直接依頼できる専門会社の例"),
    "examples": [
        (("FULL IMPORT SERVICE", "一括委託"), "My Car Import",
         ("Port collection, customs, NOVA, applicable modifications, IVA/MOT, DVLA registration and delivery.", "港からの回収・通関・NOVA・必要な仕様変更・IVA/MOT・DVLA登録・配送。"),
         ("Official service page [U1]", "公式サービス案内 [U1]"), "https://mycarimport.co.uk/import-from/japan/"),
        (("CUSTOMS AND LOGISTICS", "通関・物流を個別委託"), "Cartwright CS",
         ("Customs clearance, NOVA support, release and delivery arrangements. Vehicle approval and DVLA registration are separate.", "輸入通関・NOVA支援・搬出・配送手配。車両認証・DVLA登録は別途依頼。"),
         ("Official service page [U2]", "公式サービス案内 [U2]"), "https://www.cartwrightcs.com/who-we-help/customs-clearance-vehicle-importers"),
    ],
    "note": ("Public service examples, not appointed or affiliated partners. Agree acceptance, fees and contracts directly. Sequence and requirements vary by vehicle. Sources U1, U2, G1–G4. This guide focuses on Great Britain.",
             "公開サービスの例であり、弊社の提携・指定業者ではありません。各社の受託可否・契約・料金は貴社が直接確認。手続の順序と適用要件は車両により異なります。U1・U2・G1–G4。主にGB向け説明。"),
}

# --- 14 prepared in Japan --------------------------------------------------
PREP = {
    "eyebrow": "PREPARED IN JAPAN",
    "h2": (["More than sourcing.", "Prepare for resale in Japan."], ["仕入れるだけではない。", "日本で、販売品質を高める。"]),
    "images": [("tyre-check", ("A technician inspecting a wheel on a lifted vehicle", "リフトアップした車両のホイールを点検する整備士")),
               ("polishing-detail", ("A technician machine-polishing a black car", "黒い車をポリッシャーで磨く整備士"))],
    "cards": [
        ("engine-check", ("A technician checking the engine bay of a silver MPV", "シルバーのミニバンのエンジンルームを点検する整備士"), ("Engine and fluids", "機関系"), ("Oil, coolant, leaks and noise", "オイル・冷却水・漏れ・異音")),
        ("brake-check", ("A technician checking a brake disc", "ブレーキディスクを点検する整備士"), ("Brakes and suspension", "足回り・ブレーキ"), ("Underbody, wear and operation", "下回り・摩耗・作動")),
        ("diagnostics", ("A diagnostic tool connected inside a vehicle", "車内で接続された故障診断機"), ("Diagnostics", "電装・故障診断"), ("Warning lights, battery and electrics", "警告灯・バッテリー・電装")),
        ("tyre-check", ("A technician inspecting a tyre and wheel", "タイヤとホイールを点検する整備士"), ("Tyres and wheels", "タイヤ・ホイール"), ("Wear, deterioration and damage", "摩耗・劣化・傷")),
        ("polishing", ("A technician polishing a car body panel", "ボディパネルを磨く整備士"), ("Exterior preparation", "外装・美装"), ("Marks, polishing and bodywork", "傷・研磨・板金等")),
        ("interior-clean", ("A technician cleaning the interior of an MPV", "ミニバンの車内を清掃する整備士"), ("Interior preparation", "内装・清掃"), ("Stains, odours and cleaning", "汚れ・臭い・清掃")),
    ],
    "box": (("Only the work you approve.", "必要な作業を、必要な分だけ。"),
            ("Post-purchase checks → itemised quote → dealer approval → work and checks → report. No unapproved additional work.", "購入後点検 → 項目別見積 → Dealer承認 → 施工・再確認 → 報告。追加作業は承認後に手配します。")),
    "note": ("Examples, not a standard checklist for every vehicle. Actual scope and price depend on the vehicle and agreed brief.", "対応例であり、全項目を標準実施するものではありません。作業内容・費用は車両と希望条件で決定します。"),
}

# --- 15 vehicle preparation report ----------------------------------------
REPORT = {
    "eyebrow": "VEHICLE PREPARATION REPORT",
    "h2": ("Prepared in Japan. Evidence for resale in the UK.", "日本で整え、英国での販売説明に。"),
    "lead": ("Illustrative before-and-after example. Document the work carried out for your onward sales conversation.", "施工前後の説明例。英国での販売説明にも活用できる、作業の見える化。"),
    "before": ("prep-before", ("Illustrative example: a silver MPV before preparation, parked in a yard", "説明例：商品化前のシルバーのミニバン（ヤードに駐車）")),
    "after": ("prep-after", ("Illustrative example: the silver MPV after preparation, in a workshop", "説明例：商品化後のシルバーのミニバン（工場内）")),
    "sample": "SAMPLE / NOT A VEHICLE RECORD",
    "title": "Vehicle Preparation Report",
    "th": [("Report field", "報告項目"), ("Content", "記載内容")],
    "rows": [
        (("Vehicle identity", "車両識別"), ("Chassis number, model, year, mileage", "車台番号、型式、年式、走行距離")),
        (("Findings", "点検結果"), ("Observed condition and unknowns", "確認した箇所と状態、未確認事項")),
        (("Approved work", "整備・交換"), ("Reason, work, brand and part numbers where available", "理由、作業内容、部品ブランド・品番（取得範囲）")),
        (("Evidence images", "証拠写真"), ("Before/after images and available records", "作業前後の写真・取得可能な資料")),
        (("Approval history", "承認履歴"), ("Approved, declined and further recommendations", "承認・見送り・追加提案")),
        (("Supporting records", "外注証憑"), ("Relevant invoices and available records", "関連する作業明細・取得資料")),
    ],
    "box": (("Support more informed resale conversations", "販売時の説明力を高める"),
            ("Explain what was checked and done in Japan using supporting records. This does not replace UK statutory testing or warranties.", "日本で確認・施工したことを、根拠資料とともに説明できます。英国の法定検査や保証を代替するものではありません。")),
    "note": ("Illustrative report structure; actual records and images relate to the individual vehicle.", "報告書の項目例。実際の写真・記録は対象車両ごとに取得します。"),
}

# --- 16 shipping & insurance ----------------------------------------------
SHIPPING = {
    "eyebrow": "SHIPPING & INSURANCE",
    "h2": ("Shipping from Japan, made clear.", "輸送費・保険・書類まで、見える化。"),
    "cards": [
        ("roro-ramp", ("Vehicles driving up the ramp of a roll-on/roll-off vessel", "RoRo船のランプを上る車両"), ("RoRo vessel", "RoRo船"),
         ("Normally loaded via a vehicle ramp; subject to dimensions, condition and space.", "通常は車両を自走で積載。船腹・寸法・走行可否等で判断。")),
        ("container", ("An MPV secured inside a shipping container", "コンテナ内に固定されたミニバン"), ("Container vessel", "コンテナ船"),
         ("Vehicle secured within a container; considered where suitable.", "コンテナ内に車両を固定。特殊条件等に応じ選択。")),
    ],
    "box": (("Marine cargo insurance", "海上貨物保険"),
            ("Review cover, exclusions, insured value, duration and claims procedures. Some policies exclude scratches or theft of parts.", "補償範囲・免責・保険価額・期間・請求手順を確認し、案件に応じた手配をご案内します。傷・部品盗難等が対象外の場合もあります。")),
    "th": [("Shipping information", "輸送情報"), ("Details", "提供内容")],
    "rows": [
        ("Vessel / Booking", ("Vessel and booking details", "船舶名・予約情報")),
        ("POL / POD", ("Port of loading / discharge", "出港地・到着港")),
        ("ETD / ETA", ("Estimated departure / arrival", "出港・到着予定日")),
        ("B/L", ("Bill of lading information", "船荷証券情報")),
        ("Insurance", ("Insurance information as applicable", "契約に応じた保険情報")),
    ],
    "h3": ("Documents for the UK customs broker and registration company", "英国の通関・登録会社へ渡す書類（案件に応じて）"),
    "th2": [("Document", "資料"), ("Purpose", "用途")],
    "rows2": [
        (("Commercial Invoice / sale record", "Commercial Invoice / 取引書類"), ("Transaction value and terms", "取引金額・購入条件")),
        (("Export Certificate", "Export Certificate"), ("Identity, registration and export records", "車台番号・登録情報・輸出証明")),
        (("B/L / insurance records", "B/L / 保険資料"), ("Shipping, collection and insurance", "輸送・受取・保険情報")),
        (("Origin / preparation records", "原産地・商品化資料"), ("Available origin evidence and preparation records", "取得できた原産地根拠・点検整備記録")),
    ],
    "note": ("Routes, costs and dates are order-specific. Schedules may change due to weather, port calls or carrier decisions.", "航路・運賃・日数は案件ごとに確認。天候・寄港地・船会社の都合等で予定は変動します。"),
}

# --- 17 about us -----------------------------------------------------------
ABOUT = {
    "eyebrow": "ABOUT US",
    "h2": ("Integrity across borders.", "国境を越えても、誠実な仕事を。"),
    "rep_label": "REPRESENTATIVE",
    "rep_name": ("Koji Kawakami", "川上 晃司"),
    "rep_alt": ("Koji Kawakami, representative of Samurai Auto Export", "Samurai Auto Export 代表 川上 晃司"),
    "rep_text": (["Kansai University graduate, with study experience in Croatia and a background in film production. Practised kendo from childhood.",
                  "Vice-captain of the West team in the 2018 All-Japan Student Kendo East–West competition, contributing to its first victory in ten years."],
                 ["関西大学卒業。クロアチア留学を経験し、映像制作に従事。幼少期から剣道に取り組む。",
                  "2018年全日本学生剣道東西対抗試合、西軍副将。西軍の10年ぶりの優勝に貢献。"]),
    "box": (("A message from our representative", "代表者からのご挨拶"),
            ("My father’s passion for cars and my time studying abroad inspired me to connect Japan with overseas markets. Guided by the courtesy and integrity I learnt through kendo, I aim to be a dependable Japan-side partner for UK motor dealers.",
             "車好きの父の影響と海外留学を通じ、日本と海外をつなぐ仕事を志しました。剣道で学んだ礼節・誠実さを大切に、英国の中古車販売店の皆様の日本側パートナーを目指してまいります。")),
    "th": [("Business information", "事業情報"), ("Details", "内容")],
    "rows": [
        (("Service name", "サービス名称"), ("Samurai Auto Export", "Samurai Auto Export")),
        (("Operator", "運営者"), ("Koji Kawakami (individual operator)", "川上 晃司（個人運営）")),
        (("Market", "事業対象"), ("UK motor dealers (B2B)", "英国中古車販売店向けB2B")),
        (("Scope", "事業範囲"), ("Japan-side sourcing and export arrangements", "日本国内での調達・輸出手配")),
        (("Website", "公式サイト"), ("samuraiautoexport.net", "samuraiautoexport.net")),
    ],
    "images": [("yard-fuji", ("A vehicle yard with Mount Fuji in the distance", "遠くに富士山が見える車両ヤード")),
               ("tyre-check", ("A technician inspecting a wheel on a lifted vehicle", "リフトアップした車両のホイールを点検する整備士")),
               ("transporter-truck", ("A car transporter carrying vehicles", "車両を運ぶ車両輸送車"))],
    "cards": [
        ("mpv-yard", ("A white MPV in a vehicle yard", "車両ヤードの白いミニバン"), ("MPVs and 4x4s", "ミニバン・4WD"), ("Alphard / Vellfire / Elgrand / Stepwgn", "Alphard / Vellfire / Elgrand / Stepwgn")),
        ("other-examples", ("Kei commercial vehicles in a yard", "ヤードに並ぶ軽商用車"), ("Other examples", "その他取扱例"), ("Jimny, kei commercials and JDM sports cars", "Jimny・軽商用車・JDMスポーツ等")),
    ],
    "note": ("Vehicle examples only; not live stock.", "車種は取扱例。現在庫ではありません。"),
}

# --- 18 founder's story (full text) ---------------------------------------
STORY = {
    "eyebrow": "FOUNDER’S STORY",
    "h2": ("The spirit behind Samurai.", "「Samurai」に込めた想い。"),
    "lead": ("Taking personal responsibility for connecting Japan with the world.", "日本と海外をつなぐ仕事を、自分の責任で。"),
    "rep_name": ("Koji Kawakami", "川上 晃司 / Koji Kawakami"),
    "rep_text": (["Practised kendo from childhood. Attended PL Gakuen Junior and Senior High Schools, graduated from Kansai University and studied at the University of Zadar in Croatia. Works in film production.",
                  "In 2018, represented the West team as vice-captain in the 65th All-Japan Student Kendo East–West Competition, contributing to the team’s first victory in ten years and receiving an outstanding player award."],
                 ["幼少期から剣道に取り組む。PL学園中学校・高等学校を経て関西大学卒業。クロアチアのザダル大学へ留学。映像制作に従事。",
                  "2018年、第65回全日本学生剣道東西対抗試合に西軍副将として出場。西軍の10年ぶりの優勝に貢献し、優秀選手に選出。"]),
    "msg_title": ("A message from our representative", "代表者からのご挨拶"),
    "msg": ([
        "My name is Koji Kawakami, from Samurai Auto Export.",
        "Thanks to my father’s love of cars, they have been a familiar part of my life since childhood. Studying in Croatia also deepened my interest in the wider world and inspired me to pursue work that connects Japan with other countries.",
        "When considering a business for overseas markets, what mattered to me was finding work I could take personal responsibility for and find genuinely rewarding. Combining that ambition with my longstanding interest in cars led me to start a vehicle export support service.",
        "I also hope to draw on my experience in film production to communicate the appeal and condition of vehicles clearly.",
        "The name “Samurai” comes from kendo, which I have practised since childhood. Respect, integrity, self-discipline and facing challenges are principles I learnt through kendo. Guided by the spirit of bushido, I have carved out my own path. The name reflects my wish to bring that same approach to work across borders.",
        "At Samurai Auto Export, we act as the Japan-side agent for UK motor dealers, arranging vehicle sourcing, purchases and export in Japan. I aim to approach each enquiry with integrity and become a dependable partner you can consult with confidence.",
    ], [
        "Samurai Auto Export の川上晃司です。",
        "車好きの父の影響で、私にとって車は幼い頃から身近な存在でした。また、クロアチアへの留学を通じて海外への関心を深め、日本と海外をつなぐ仕事に取り組みたいと考えるようになりました。",
        "海外市場に向けた事業を考える中で、大切にしたのは、自分自身が責任を持って取り組めること、そして仕事としてやりがいを感じられることでした。その思いと、身近にあった車への関心が結びつき、車の輸出を支援する事業を始めました。",
        "これまで取り組んできた映像制作の経験も、車両の魅力や状態を分かりやすく伝えることに生かしていきたいと考えています。",
        "「Samurai」という名前の原点は、幼少期から打ち込んできた剣道にあります。礼節や誠実さを重んじ、自らを律し、困難に向き合う。剣道を通じて学んだ武士道の精神を支えに、自分の道を切り拓いてきました。その姿勢を、国境を越える仕事にも貫きたいという思いを込めています。",
        "Samurai Auto Export では、英国の中古車販売店の皆様の代理人として、日本での車両探し・購入・輸出手配を代行します。一つひとつの依頼に誠実に向き合い、安心して相談していただけるパートナーを目指してまいります。",
    ]),
    "sign": ("Koji Kawakami | Representative", "代表 川上 晃司"),
}

# --- 19–23 FAQ (38 questions) ---------------------------------------------
FAQ = [
    {"id": "faq-service", "eyebrow": "FREQUENTLY ASKED QUESTIONS / SERVICE & SOURCING", "h3": ("Service and sourcing", "サービス・調達"), "page": "19", "qa": [
        (("Can I start with one car?", "1台から依頼できますか？"), ("Yes. Compare one vehicle while keeping your current suppliers.", "はい。既存仕入先を維持したまま1台からご相談ください。")),
        (("Do you work with private buyers?", "個人でも依頼できますか？"), ("Our service is designed for UK motor dealers.", "英国の中古車販売店向けB2Bサービスです。")),
        (("Do I have to change supplier?", "現在の仕入先を変更する必要は？"), ("No. Use us alongside your existing sourcing channels.", "いいえ。新たな日本側の調達ルートとして併用いただけます。")),
        (("Which vehicles can you source?", "どんな車種を探せますか？"), ("MPVs, 4x4s, kei commercials and sports cars, subject to availability and import suitability.", "ミニバン、4WD、軽商用車、スポーツカー等、ご希望条件で探索します。輸入適合性は個別確認です。")),
        (("Can you source from dealer stock?", "販売店在庫からも買えますか？"), ("Yes. We compare trade auctions with domestic dealer stock, subject to purchase and export eligibility.", "はい。業者オークションと国内販売店の候補を比較します。購入・輸出可否は車両ごとに確認します。")),
        (("Can I send a vehicle listing?", "車両URLを送ってもいいですか？"), ("Yes. Send the listing link, desired price and specifications.", "はい。掲載URL・希望価格・仕様をお知らせください。")),
        (("Can I set a maximum bid?", "上限入札額は指定できますか？"), ("Yes. We proceed within the approved maximum and conditions.", "はい。承認された上限と条件の範囲で買付を進めます。")),
        (("What if the bid is unsuccessful?", "落札できなかった場合は？"), ("We report the result and agree whether to continue the search. Any charges or funds held follow the agreed terms.", "結果をご案内し、条件を維持するか再探索するかを確認します。費用・預り金の扱いは個別取引条件によります。")),
    ]},
    {"id": "faq-inspection", "eyebrow": "FREQUENTLY ASKED QUESTIONS / INSPECTION & PREPARATION", "h3": ("Inspection and preparation", "点検・整備・報告"), "page": "20", "qa": [
        (("Is every car physically inspected before purchase?", "購入前に現車を見られますか？"), ("Before purchase we review supplier records and information. A physical pre-purchase inspection depends on availability; it is not guaranteed.", "購入前は仕入先の資料・情報を基に確認します。実車検査の可否は個別確認で、全車の事前検査は保証しません。")),
        (("Does an auction sheet guarantee condition?", "評価票は品質保証ですか？"), ("No. An auction sheet is third-party information and cannot establish every defect or subsequent change.", "いいえ。第三者の検査情報であり、隠れた不具合や状態の変化を完全に確認できるものではありません。")),
        (("Can accident repair history and smoking be checked?", "修復歴・喫煙歴は確認できますか？"), ("We check available supplier information and, after purchase, observable condition. Unknown items remain unknown.", "資料や仕入先情報を確認し、購入後は可能な範囲で現車を確認します。未確認情報は未確認として扱います。")),
        (("What happens if a fault is found after purchase?", "購入後に不具合が見つかったら？"), ("We explain the condition, options and costs so you can decide how to proceed.", "状態・必要作業・費用をご案内し、対応方針をご相談します。")),
        (("Is preparation compulsory?", "整備は必須ですか？"), ("Preparation is tailored to the vehicle and your brief. Safety or shipping issues must be addressed before dispatch.", "希望や状態に応じ提案します。安全・輸送条件に影響する問題があれば、出荷前に対応を協議します。")),
        (("Will you authorise extra work without me?", "勝手に追加作業されませんか？"), ("Additional work is quoted and arranged only after approval.", "追加作業は内容と費用を提示し、承認後に手配します。")),
        (("Can I request photos or video?", "写真や動画を依頼できますか？"), ("You may request images before or after purchase; availability depends on suppliers and circumstances.", "購入前後の撮影要望を受け付けます。現場・資料の状況により対応範囲は異なります。")),
        (("What is a Preparation Report?", "Preparation Reportとは？"), ("A record of available inspection findings, approved work, parts and supporting images.", "確認箇所・施工内容・使用部品・写真等を、取得できた証拠に基づいてまとめる報告書です。")),
    ]},
    {"id": "faq-fees", "eyebrow": "FREQUENTLY ASKED QUESTIONS / FEES, PAYMENT & SHIPPING", "h3": ("Fees, payment and shipping", "料金・支払い・輸送"), "page": "21", "qa": [
        (("What is your fee?", "手数料はいくらですか？"), ("10% of the purchase price or £500 per vehicle, whichever is higher.", "車両1台につき、車両購入価格の10％または£500の高い方です。")),
        (("What costs are separate?", "手数料以外に何が必要ですか？"), ("Vehicle costs, actual inspection/preparation work, freight, insurance, taxes and UK port, clearance, testing, registration and delivery charges are quoted separately.", "車両・点検整備実作業・物流・保険・税金・英国の港湾・通関・検査・登録・配送費用等を個別見積します。")),
        (("When do I pay?", "いつ支払いますか？"), ("Funds are normally confirmed before purchase. Payees, currencies, deadlines and additional costs are agreed for each order.", "購入前の資金確認を基本とします。支払い先・通貨・期限・追加費用の扱いは個別の取引条件で確認します。")),
        (("Can I cancel an order?", "キャンセルできますか？"), ("Cancellation depends on purchase status and the agreed terms. Confirm the conditions before authorising a bid.", "購入前後や承認の状況で扱いが異なります。買付前に個別条件をご確認ください。")),
        (("How long does delivery take?", "何日で届きますか？"), ("Timing depends on sourcing, preparation, vessel availability, route, UK customs clearance, registration and transport. Estimated dates are provided for each order.", "探索期間・整備・船腹・航路・英国の通関・登録・配送により異なります。出港・到着予定は個別にご案内します。")),
        (("Can I specify a destination port?", "希望の港を指定できますか？"), ("Tell us your preferred port; we check available sailings and ports served by your customs and transport companies.", "希望港を伺い、航路・船腹・通関業者・車両輸送会社の対応港と照合します。")),
        (("What is the difference between RoRo and containers?", "RoRoとコンテナの違いは？"), ("RoRo normally uses a vehicle ramp; containers carry vehicles secured within a container.", "RoRoは通常自走積載、コンテナはコンテナ内に車両を固定して輸送します。")),
        (("What about damage in transit and insurance?", "輸送中の損傷・保険は？"), ("Check the cover, exclusions and claims procedure before shipment. If damage occurs, preserve evidence and notify the relevant provider promptly.", "補償・免責・請求手順を契約前に確認します。損傷があれば写真・書類を保全し、契約先へ速やかに連絡します。")),
    ]},
    {"id": "faq-uk", "eyebrow": "FREQUENTLY ASKED QUESTIONS / UK ARRIVAL & TAX", "h3": ("UK arrival and taxes", "英国到着後・税金"), "page": "22", "qa": [
        (("What happens when the car arrives in the UK?", "英国到着後は何をすれば？"), ("Before departure, nominate the UK customs and registration companies. We provide the B/L, invoice and export certificate. They handle clearance, NOVA, applicable testing, registration and delivery within the agreed scope.", "出港前に英国の通関・登録・配送会社を指定し、B/L・Invoice・輸出証明書等を渡します。通関、NOVA、必要な検査・DVLA登録、配送を各委託先が担当します。")),
        (("Can I keep my customs, registration and transport companies?", "現在の通関・登録・配送会社を利用できますか？"), ("Yes. We can hand over to your nominated customs, registration and transport providers.", "はい。現在ご利用中の通関・登録・物流業者への引継ぎが可能です。")),
        (("What if I have not appointed a UK import company?", "英国に輸入代行会社の取引先がない場合は？"), ("Consider My Car Import for a full service or Cartwright CS for customs and NOVA support. Agree charges and contracts directly; these are examples, not appointed partners.", "My Car Import等の一括委託先、またはCartwright CS等の通関専門業者を検討できます。契約・費用は貴社が直接確認します（提携先ではありません）。")),
        (("Is every Japanese car duty-free?", "関税は全車0％ですか？"), ("No. Classification, origin rules and valid evidence for the preference claim must be satisfied.", "いいえ。対象品目・原産地規則・特恵申請の根拠が必要です。")),
        (("Is import VAT still due?", "輸入VATはどうなりますか？"), ("Import VAT is separate. Confirm the rate, accounting and recovery with your UK broker or tax adviser.", "原則別途です。税率・申告・控除可否は英国側の通関業者や税務担当者にご確認ください。")),
        (("What is NOVA?", "NOVAとは何ですか？"), ("NOVA notifies HMRC of the vehicle’s arrival; the usual deadline is 14 days after import.", "車両到着をHMRCに通知する手続です。原則として輸入後14日以内に行います。")),
        (("What are MOT, IVA and DVLA?", "MOT・IVA・DVLAとは？"), ("MOT is a roadworthiness test, IVA an individual approval route where required, and DVLA handles registration and vehicle tax.", "MOTは車両検査、IVAは必要な場合の個別車両認証、DVLAは登録・課税手続の機関です。適用は車両によります。")),
        (("Can I drive the car immediately in Britain?", "英国でそのまま公道走行できますか？"), ("Not automatically. Complete applicable approval, registration, tax and insurance requirements, and arrange lawful transport.", "いいえ。必要な承認・登録・課税・保険等を確認し、適法な方法で搬送してください。")),
    ]},
    {"id": "faq-dealer", "eyebrow": "FREQUENTLY ASKED QUESTIONS / DEALER BUSINESS", "h3": ("Resale and repeat sourcing", "販売・継続仕入れ"), "page": "23", "qa": [
        (("Can the car be delivered to my premises?", "店舗まで配送できますか？"), ("A UK vehicle transporter or full-service vehicle importer can quote delivery to your dealership or workshop.", "英国の車両輸送会社または一括輸入代行会社へ、店舗・工場までの配送を直接ご依頼いただけます。")),
        (("Are Japanese parts available in the UK?", "日本の部品は英国で入手できますか？"), ("Availability depends on model and part number. We can identify available part details; check UK availability separately.", "車種・部品番号により異なります。必要に応じ部品情報を確認し、英国側で入手性をご確認ください。")),
        (("Will UK modifications be required?", "英国仕様への変更は必要ですか？"), ("A UK testing and registration company or workshop assesses the vehicle-specific requirements.", "車両・年式・適用制度に応じて、英国の車両検査・登録専門会社や整備工場で必要項目を確認します。")),
        (("Can I estimate dealer gross profit?", "粗利の試算はできますか？"), ("We can model purchase, transport, taxes, UK clearance/registration/delivery and resale assumptions. Profit is not guaranteed.", "日本の仕入価格、物流、税・英国の通関・登録・配送費用、販売価格等から参考試算します。実際の利益は保証しません。")),
        (("Can you support repeat sourcing?", "継続仕入れにも対応できますか？"), ("Tell us your target volume and stock profile. Each purchase remains subject to agreed conditions and funds.", "ご希望台数や車種条件をご相談ください。各車両の購入条件と資金を確認して進めます。")),
        (("Which documents will I receive?", "必要な書類は何ですか？"), ("We hand over available transaction, export, shipping, origin and vehicle/preparation records appropriate to the order.", "取引書類、輸出証明、船荷証券、取得済みの原産地資料、車両・整備情報等を案件に応じて引き継ぎます。")),
    ]},
]
FAQ_DEALER_IMAGES = [("dealer-forecourt", ("Used cars lined up outside a dealership", "販売店の前に並ぶ中古車")),
                     ("polishing-detail", ("A technician machine-polishing a black car", "黒い車をポリッシャーで磨く整備士")),
                     ("uk-transporter", ("A car transporter outside a UK dealership", "英国の販売店前の車両輸送車"))]

# --- 24 quote request ------------------------------------------------------
QUOTE = {
    "eyebrow": "LET’S START WITH ONE VEHICLE",
    "h2": (["Before your next purchase,", "compare just one vehicle."], ["次の仕入れの前に、", "まずは1台だけ比較。"]),
    "lead": ("There is no need to replace your current supplier.", "今の仕入先を変える必要はありません。"),
    "images": [("handover-uk", ("Two people agreeing a vehicle handover outside a workshop", "工場の前で車両の引渡しを確認する二人")),
               ("uk-forecourt", ("Imported MPVs outside a UK workshop", "英国の工場前に並ぶ輸入ミニバン"))],
    "box": (("Request a quote with a model or a listing URL.", "見積もり相談は、車種またはURLから。"),
            ("Send your desired model, year and budget, details of a car you normally buy, or a Japanese listing URL.", "希望車種・年式・予算、普段仕入れている車両情報、または気になる日本国内の車両URLをお送りください。")),
    "send_label": "WHAT TO SEND",
    "send_title": ("Please send us the following details.", "以下の情報をお送りください。"),
    "send": [
        (("Company and contact name", "会社名・ご担当者名"), ("Your dealership and the name of your contact person", "貴社名とご担当者のお名前")),
        (("Preferred make, model and year", "希望車種・年式"), ("The vehicle you would like us to find", "メーカー・車種・年式など")),
        (("Budget and mileage", "予算・走行距離"), ("Your target budget and preferred mileage", "ご希望の予算と走行距離")),
        (("Vehicle URL (optional)", "気になる車両のURL（任意）"), ("A Japanese vehicle listing, if you have one", "日本国内の車両掲載ページなど")),
    ],
    "other": ("Other enquiries: services, quotations or UK import, registration and transport arrangements.", "その他：ご希望のサービスや英国側の手配に関するご相談も承ります。"),
    "only": ("Send only what you know. An enquiry is not a purchase order.", "分かる範囲だけで構いません。お問い合わせは購入注文ではありません。"),
    "reply": ("Alternatively, simply reply to the email you received from us.", "受信した営業メールにそのまま返信していただくことも可能です。"),
    "visit": ("Visit our website", "公式サイトを見る"),
}

# --- 25–26 sources ---------------------------------------------------------
SOURCES = {
    "eyebrow": "SOURCES & COMPARISON BASIS",
    "h2": ("Sources and comparison basis", "出典・比較条件"),
    "refs_label": (("References 1/2", "参照情報 1/2"), ("References 2/2", "参照情報 2/2")),
    "refs1": [
        ("C1", "C6 Imports – service levels and pricing", "https://c6imports.com/pricing"),
        ("C2", "JPN – fees and UK preparation packages", "https://www.j-pn.co.uk/importing/our-fees/"),
        ("C3", "Autoselecta – terms (9 October 2026)", "https://www.autoselecta.com/terms"),
        ("C4", "Jap Imports UK – import guide and fee bands", "https://www.japimportsuk.com/the-definitive-guide-to-importing-cars-from-japan/"),
        ("C5", "Coggy Cars – FAQ and fee basis", "https://coggycars.com/faq/"),
        ("C6", "Daizawa Garage – how to buy and fee schedule", "https://daizawa.co.uk/how-to-buy/"),
        ("U1", "My Car Import – Japan route / UK-port takeover", "https://mycarimport.co.uk/import-from/japan/"),
        ("U2", "Cartwright CS – customs clearance for vehicle importers", "https://www.cartwrightcs.com/who-we-help/customs-clearance-vehicle-importers"),
        ("G1", "GOV.UK – importing vehicles", "https://www.gov.uk/importing-vehicles-into-the-uk"),
        ("G2", "GOV.UK – HMRC/NOVA", "https://www.gov.uk/importing-vehicles-into-the-uk/telling-hmrc"),
        ("G3", "GOV.UK – VAT and duty", "https://www.gov.uk/importing-vehicles-into-the-uk/paying-vat-and-duty"),
        ("G4", "GOV.UK – vehicle approval", "https://www.gov.uk/importing-vehicles-into-the-uk/getting-vehicle-approval"),
        ("G5", "GOV.UK – UK–Japan CEPA, importer’s knowledge", "https://www.gov.uk/government/publications/uk-japan-cepa-guidance-on-importers-knowledge/uk-japan-cepa-guidance-on-importers-knowledge"),
        ("G6", "JETRO – UK–Japan tariff phase-out schedule", "https://www.jetro.go.jp/ext_images/world/europe/eu/epa/pdf/jpuk_epa.pdf"),
        ("G7", "HMRC – second-hand motor vehicle VAT margin scheme (2 Nov 2026 update)", "https://www.gov.uk/guidance/buying-and-selling-second-hand-motor-vehicles-using-the-vat-margin-scheme"),
    ],
    "refs2": [
        ("M1", "Carsensor – Alphard 240S, 2013 / 126,000 km", "https://www.carsensor.net/usedcar/bTO/s009/f002/m002/g018/index.html?PMAX=999999&PMIN=900000&PTN=1&YMAX=2013&YMIN=2013"),
        ("M2", "AskCar – 2013 Alphard market, 28 Nov 2026", "https://www.askcar.co.uk/used-cars/toyota/alphard/2013"),
        ("M3", "Carsensor – 2013 Elgrand 250 Highway Star / 82,000 km", "https://www.carsensor.net/usedcar/detail/AU7554442766/index.html"),
        ("M4", "AskCar – 2013 Elgrand market, 26 Nov 2026", "https://www.askcar.co.uk/used-cars/nissan/elgrand/2013"),
        ("M5", "Carsensor – 2014 Stepwgn Spada Z Cool Spirit / 102,000 km", "https://www.carsensor.net/usedcar/detail/AU7375119513/index.html"),
        ("M6", "AskCar – 2014 Stepwagon, 58,300 miles, 9 Nov 2026", "https://www.askcar.co.uk/car/honda-stepwagon-2014-a8853a5e5873"),
    ],
    "note": ("Public information retrieved 30 November 2026 JST, including indexed page extracts. Listing availability has not been confirmed. Competitor fees are published plans only. Formal quotes and UK contracts are order-specific.",
             "公開情報取得：2026年11月30日JST（検索取得本文を含む）。掲載価格は取得時の記録で、現在庫・販売可否は未確認です。競合料金は公開プランのみ。車両・輸送・税金・整備の正式見積および英国側の契約条件は個別確認。"),
    "box": (("How to read the comparisons", "比較の読み方"),
            ("Different scopes and fee bases mean the tables do not rank providers by price or guarantee profit.", "サービス内容・費用の分母が異なるため、安さの順位や利益保証を示すものではありません。")),
    "images_note": ("Except for the representative photograph, images are created for illustrative purposes. They do not depict actual facilities, staff, stock, advertised vehicles, work records or transactions of Samurai Auto Export or the companies compared.",
                    "代表者紹介の写真を除き、掲載画像は説明用に作成したイメージです。自社・比較対象企業の実際の設備、スタッフ、在庫、価格調査の対象車両、施工記録または取引実績を示すものではありません。"),
}

FOOT_LINE = ("For UK motor dealers | 2 December 2026", "英国中古車販売店向けサービス案内 | 2 Dec 2026")
