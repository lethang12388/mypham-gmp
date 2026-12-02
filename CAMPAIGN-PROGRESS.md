# Chiến dịch 4 trang × 60 bài (yêu cầu 01/12/2026)
Pages: TOC=108632730506945 (toc.json, img GitHub toc-tai-nha/), DD=1528591160330706, SK=1416857271517594, TH=771739426033142
Times: TOC/DD/SK 11:30 & 20:30 ICT from 03/12; TH 11:30 & 19:30 from 09/12 (existing TH posts until 08/12)
Facebook limit 29 days -> days 29-30 (TOC/DD/SK: 31/12, 01/01) & TH days 23-30 need later scheduling job.
Scheduling: print json.dumps(caption) in batches, create_photo_post; verify with list_scheduled_posts vs json.
## Done
- TOC scheduled: P[0:56] (d01..d28) — verify next; d29-30 later
- DD built+rendered+pushed (hieu-ve-dinh-duong/). Scheduling: P[0:56] done + VERIFIED 0 diff (page also has 1 pre-existing post 02/12 12:30Z, not ours). d29-30 later.
- SK built+rendered+pushed (song-khoe-bon-phuong/). Page has 1 pre-existing post 02/12 13:00Z. Scheduling: P[0:24] done (d01..d12) (jsDelivr fails sometimes -> retry raw URL)
