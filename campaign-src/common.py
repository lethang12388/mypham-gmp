import json
SLOT={'TOC':('04:30','13:30'),'DD':('04:30','13:30'),'SK':('04:30','13:30'),'TH':('04:30','12:30')}
from datetime import date,timedelta
def build(page,start,posts,head,cta,disc,tags,outfile):
    out=[]
    for p in posts:
        d,s=p['d'],p['s']
        day=start+timedelta(days=d-1)
        t=SLOT[page][s-1]
        sid=f"d{d:02d}-{'1130' if s==1 else ('1930' if page=='TH' else '2030')}"
        L=[f"{head} · Ngày {d}/30","",p['T'].upper(),"",f"👉 {p['H']}",""]
        if p.get('R'):
            L+=["📚 Tuần này mình đã cùng tìm hiểu:"]+[f"• {x}" for x in p['R']]+["",f"✅ Gợi ý: {p['K']}",""]
        else:
            L+=["💭 Bạn có đang gặp?"]+[f"• {x}" for x in p['P']]+["",f"🔁 Cách nhiều người hay làm: {p['U']}","","🔬 Hiểu thêm:"]+[f"• {x}" for x in p['S']]+["","🏠 Chủ động tại nhà:"]+[f"{n}️⃣ {x}" for n,x in zip("123",p['A'])]+["",f"✅ Đã được khuyến nghị: {p['K']}",""]
            if p.get('W'): L+=[f"⚠️ {p['W']}",""]
        L+=["━━━━━━━━━━",cta,"",f"📚 Nguồn: {p['src']}",f"ℹ️ {disc}","",' '.join(tags+[p['tag']])]
        cap='\n'.join(L)
        out.append(dict(id=sid,page=page,d=d,sched_utc=f"{day.isoformat()}T{t}:00Z",caption=cap,label=p['lab'],icon=p['ic'],hook=p['H'],title=p['T'],fact=p.get('F',p['K']),src=p['src']))
    out.sort(key=lambda x:x['sched_utc'])
    json.dump(out,open(outfile,'w'),ensure_ascii=False,indent=0)
    return out
BAD=r"chia sẻ nếu|bình luận [“\"0-9]|tag (một|\d)|thả tim|like để|khỏi hẳn|100%|thần dược|chữa dứt điểm|SỐC|đặc trị|cam kết|tuyệt đối khỏi|Biviota|D-VINE|Dymod|mua ngay|giảm giá|inbox"
