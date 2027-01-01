# Linh-Chinese-Self-HSK4 — template & cú pháp

Web tĩnh trên GitHub Pages: https://linhnk213.github.io/Linh-Chinese-Self-HSK4/
Repo: `linhnk213/Linh-Chinese-Self-HSK4`, nhánh `main`, thư mục gốc. Mỗi lần push, Pages tự build lại (~1 phút).

## Cấu trúc

```
index.html              # toàn bộ giao diện + JS (một file, không build)
.nojekyll
assets/book-4a.jpg      # bìa 新HSK教程 4上 (tỉ lệ ~0.69)
assets/book-4b.jpg      # bìa 新HSK教程 4下
lessons/index.json      # danh sách bài "Tự học nâng cao" (mới nhất đứng đầu)
lessons/DD-MM.json      # từng bài nâng cao
textbook/index.json     # danh sách quyển + lesson giáo trình
textbook/<book>-<id>.json   # từng lesson giáo trình, vd 4a-3.json
dict/000…255.json       # từ điển Trung–Việt CVDICT (CC BY-SA 4.0), tạo bằng dict/build.py
dict/cum-tu.json         # cụm hay đi kèm + ví dụ soạn sẵn: {"từ":{"c":[[cụm,pinyin,nghĩa]],"ex":[[câu,pinyin,nghĩa]]}}
```

## Đường dẫn (hash route)

| Hash | Trang |
|---|---|
| `#home` | Trang chủ, 2 thẻ: Tự học nâng cao / Tự học Giáo trình |
| `#nc` | Danh sách bài nâng cao |
| `#bai-DD-MM` | Một bài nâng cao |
| `#gt` | Chọn quyển (4上 / 4下) |
| `#gt-4a` | Danh sách lesson của một quyển |
| `#gt-4a-3` | Một lesson giáo trình |

## 1. Thêm bài "Tự học nâng cao" (định dạng có cấu trúc — dùng cho bài mới)

1. Tạo `lessons/DD-MM.json` theo schema dưới.
2. Thêm một dòng vào **đầu** `lessons/index.json`:
   `{"id":"DD-MM","date":"DD/MM/YYYY","title":"<tiêu đề Hán ngắn>","full":"<tiêu đề Hán đầy đủ>","py":"<pinyin>","vi":"<chủ đề tiếng Việt ngắn>","n":9,"ic":"<svg của 1 thẻ từ tiêu biểu, bỏ width/height>","icw":"<từ đó>"}`
3. Push.

Schema `lessons/DD-MM.json` (chuỗi có thể chứa HTML; `[zh,py,vi]` = mảng 3 phần tử):

```
id, date, title, full, py, vi
goals    : "<ul><li>…</li></ul>"
teacher  : HTML khối .teacher (老师的话)        culture : HTML khối .culture
vocab    : [{w, py, cl (từ loại), m (nghĩa), tip (mẹo nhớ/HV), ic (svg 100×100)}]   → A1 thẻ lật
phr      : [{w, py, lt, m, ex:[zh,py,vi]}]                                       → A1 cụm từ
gram     : [{t (cấu trúc), x (giải thích), ex:[[zh,py,vi],…], n (lưu ý)}]         → A2
slang    : [{w, py, cl, m, lit (nghĩa đen), real, ex:[zh,py,vi], ic}]             → A3
conf     : [{b (chữ dễ nhầm), py, d, tip, ex:[zh,py,vi]}]                         → A4
reading  : {title, py, vi, paras:[[zh,py,vi]], words (HTML từ mới), qs:[{q:[zh,py,vi], a:[zh,py,vi]}]}  → A5
           words: mỗi từ một dòng, đúng mẫu <div class="note nw"><b>Từ mới trong bài</b><ul><li><span class="zh">重庆</span><span class="nt"><span class="py">chóngqìng</span> Trùng Khánh</span></li>…</ul></div>
reflex   : [{s (tình huống), a:[zh,py,vi]}]                                     → B6 (nút 5 giây)
task, mindmap (svg trong .mm), mmtip, speech:[[zh,py,vi]], warnB7              → B7 bài nói HSKK
           mindmap được mmTree() trong index.html đổi thành sơ đồ bấm mở (đề bài → ý chính → cách triển khai).
           Giữ đúng kiểu chữ svg như các bài cũ: đề bài text-anchor="middle" đậm; tên ý chính fill="#fff" đậm;
           ý triển khai chữ thường; pinyin font-style="italic" đứng ngay sau dòng chữ Hán của nó.
quotes   : [{src, zh, py, vi, n}]                                               → B8
ex       : bài tập B9, mỗi bài {type, title, box, qs, ans:[[zh,py,vi]], …}
           type "pick"   : opts[], key[] (chỉ số đáp án)        — chọn trong ô
           type "choice" : choices[[…]], key[] (chuỗi đáp án)    — bấm nút
           type "order"  : tokens[[mảnh…]]                       — ghép câu, so với ans
           type "match"  : pairs[[hán, chữ cái, nghĩa]], key[]   — nối nghĩa
           type "reveal" : chỉ qs + ans, mỗi câu có ô tự viết để so với đáp án mẫu (nhiều đáp án cách nhau bằng “ / ”)
jiyu     : HTML lời nhắn cuối bài
warnA1…warnA4 : HTML khối .warn (lỗi hay gặp)
```

Các mục A1…B9 cố định: Thẻ từ vựng · Ngữ pháp · Tiếng lóng · Chữ dễ nhầm · Đoạn đọc · Phản xạ nhanh · Bài nói HSKK · Trích dẫn · Bài tập.

### Định dạng "html" (các bài cũ 18/11 → 04/12)

`{"fmt":"html", id, date, title, full, py, vi, goals, pre (HTML teacher+culture), secs:[{c:"A1", s:"nhãn ngắn ở thanh mục", t:"tiêu đề đầy đủ", h:"HTML nội dung"}], sets:{c0:[thẻ…]}}`
Trong `h`, chỗ đặt thẻ lật: `<div class="cards" data-set="c0"></div>`; đáp án: `<button class="show" type="button">Xem đáp án</button><div class="ans" hidden>…</div>`.

## 2. Thêm lesson "Giáo trình" (新HSK教程)

1. Tạo `textbook/4a-<id>.json` (quyển hạ: `4b-<id>.json`).
2. Thêm vào `textbook/index.json` → `books[k].lessons`: `{"id":<id>,"zh","py","vi","topic","n":<3 + số phần bài tập>,"ic":"<svg minh hoạ, tuỳ chọn>"}`.

Schema lesson giáo trình:

```
id, zh, py, vi, topic
texts    : [{n, zh, vi}]                         # các bài khoá 1–4
words    : [{h (chữ), p (pinyin), t (từ loại), v (nghĩa), x (bài khoá số), ex:[[zh,py,vi]×3], n? (ghi chú)}]
grammar  : [{k (cấu trúc), py, vi, form, ex1 (giải thích), ex:[[zh,py,vi]], tips:[…], book?:[[câu SGK, py, vi]]}]
practice : [{type, title "Phần N · 中文 — tiếng Việt", ins, …}]
   fill  : groups:[{opts:[6 từ], items:[{q (có ____), a, ans:[zh,py,vi], why}]}]   # a phải trùng một từ trong opts
   order : items:[{o:{A,B,C}, a:"BCA", alt?:["CBA"], ans:[zh,py,vi], why}]   # alt = thứ tự khác cũng đúng
   mc    : items:[{pass, q, o:[4], a:<chỉ số>, ans:[zh,py,vi], why}]
   long  : head, pass:[đoạn], items:[mc…], tf:[{q, a:true|false, ans:[zh,py,vi]}]
   write : items:[{q, ans:[zh,py,vi], alt?:[câu khác cũng đúng]}]   # q bắt đầu bằng “连词成句: a / b / c” → ghép từ; còn lại → ô tự viết
   book  : items:[[số câu, zh, py, vi]]      # đáp án SGK
```

Mọi phần bài tập đều phải làm được và chấm được: làm hết các câu rồi bấm “Kiểm tra đáp án”; “Làm lại” chỉ làm lại câu sai, câu đúng giữ nguyên (Linh yêu cầu).

Trang lesson tự sinh mục: T1 Thẻ từ · T2 Từ vựng & ví dụ · T3 Ngữ pháp · P1…Pn bài tập.

## Quy ước nội dung (theo yêu cầu của Linh)

- Chuẩn HSK4 theo HSK 3.0, nội dung đời sống hiện đại, nhiều cách nói của giới trẻ.
- Pinyin viết thường toàn bộ, đặt ngay dòng dưới chữ Hán; đoạn đọc: pinyin thành một khối dưới cả đoạn.
- Đáp án đặt ngay dưới từng bài (ẩn sau nút "Xem đáp án"); có gợi ý cho phản xạ nhanh và bài nói mẫu.
- Trích dẫn: câu có thật từ sách/tiểu thuyết/phim giới trẻ TQ biết, đã kiểm chứng.
- Hội thoại "A：… B：…" tự xuống dòng theo người nói.

## Giao diện (đã có sẵn trong index.html)

- Phông chữ Hán mặc định 霞鹜文楷 (LXGW WenKai Screen, jsDelivr); đổi được Tống (Noto Serif SC) / Hắc (Noto Sans SC).
- Máy tính ≥1000px: mục lục dọc dính bên trái; điện thoại: thanh mục ngang.
- Ngữ pháp: mỗi `<div class="gram">` có `<div class="gt">` ở đầu tự thu gọn còn đề mục; chạm mới mở, mỗi lần một điểm (foldGram).
- Mỗi mục có nút Đóng ✕ / Mở ▾, "Đóng mục này ↑", "Đánh dấu đã học xong" (lưu localStorage).
- Web tự nhớ chỗ đang học (localStorage `lcs:last`, `lcs:pos`): mở lại trang là về đúng chỗ, kể cả phần đang mở và bài làm dở. Bài mới không cần làm gì thêm.
- Nút về đầu trang (trái dưới), tìm kiếm không dấu (phải dưới), loa đọc bằng speechSynthesis —
  ưu tiên giọng Natural/Online (Edge: 晓晓 Xiaoxiao); không gắn loa trong .tips, .form, .zi.

- Bôi đen chữ Hán trong bài, hoặc bấm giữ chữ trên thẻ từ / nút đáp án (chạm nhanh vẫn lật thẻ, chọn đáp án) → khung tra từ: pinyin, nút đọc, nghĩa (ưu tiên nghĩa trong bài, rồi CVDICT), 1–2 câu ví dụ
  tự lấy từ các bài trên web, cụm hay đi kèm
  (từ vựng mới của bài mới: thêm 2–3 cụm vào dict/cum-tu.json).
  Từ nào trong bài chưa có câu ví dụ thì thêm 1–2 câu vào "ex" của từ đó trong dict/cum-tu.json.
  Lấy câu người Trung nói thật hằng ngày (lời thoại phim: scutcyr/CPED, bistu-nlp-lab/CRECIL; trò chuyện: thu-coai/KdConv; câu mẫu: Tatoeba), không tự nghĩ ra câu. Chỉ tự soạn khi các nguồn này không có, và dùng cách nói quen thuộc.

## Kiểm tra trước khi push

1. `node -e` parse các khối `<script>` của index.html.
2. Chạy `python3 -m http.server` + Playwright: mở `#home`, `#nc`, `#gt`, từng bài mới; bấm tab mục, mở đáp án; khổ 1440px và 390px; không có lỗi console.
3. Push lên `main`, đợi ~1 phút, mở trang thật (Ctrl+F5).
