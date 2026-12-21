#!/usr/bin/env python3
"""Rebuild the two publication search indexes and RSS feeds from local article HTML."""
from pathlib import Path
from html.parser import HTMLParser
from datetime import date, datetime, timezone
from email.utils import format_datetime
import json
import re
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
ORIGIN="https://hkikramul.github.io"
SITES={
    "east-bengal-renaissance":("পূর্ববঙ্গ নবজাগরণ | East Bengal Renaissance","ইতিহাস, সংস্কৃতি, সমাজ ও প্রকৃতি"),
}
SKIP={"index.html","en.html","editor.html","our-commitment.html","1971-our-identity.html","app-library.html","offline.html",
      "index-en.html","archive.html","archive-en.html","topics.html","topics-en.html","search.html","search-en.html","programmes.html","programmes-en.html"}
class Meta(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title=[];self.in_title=False;self.meta={};self.date="";self.redirect=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="title":self.in_title=True
        if tag=="meta":
            if (a.get("http-equiv") or "").lower()=="refresh":self.redirect=True
            self.meta[a.get("property") or a.get("name") or ""]=a.get("content") or ""
        if tag=="time" and not self.date:self.date=a.get("datetime","")
    def handle_endtag(self,tag):
        if tag=="title":self.in_title=False
    def handle_data(self,data):
        if self.in_title:self.title.append(data)
def date_value(value):
    try:return date.fromisoformat(value[:10]).isoformat()
    except (ValueError,TypeError):return ""
def write_index(site, name, description):
    folder=ROOT/site
    # Dates checked by hand for older EBR articles; a correction date is not a publication date.
    known_dates={row[l]:row.get("date","") for row in json.loads((ROOT/"content/ebr/legacy-articles.json").read_text(encoding="utf-8")) for l in ("bn","en") if l in row}
    articles=[]
    for f in sorted(folder.glob("*.html")):
        if f.name in SKIP:continue
        source=f.read_text(encoding="utf-8")
        p=Meta();p.feed(source)
        if p.redirect or not re.search(r"<(?:main|article)\b",source,re.I):continue
        title=p.meta.get("og:title") or "".join(p.title).strip()
        if not title:continue
        title=re.sub(r"\s+[|·]\s+(?:East Bengal Renaissance|East Bengal Bijnan Parishad|পূর্ববঙ্গ নবজাগরণ|পূর্ববঙ্গ বিজ্ঞান পরিষদ).*$","",title,flags=re.I)
        row={"title":title,"url":f"{ORIGIN}/{site}/{f.name}"}
        summary=p.meta.get("og:description") or p.meta.get("description")
        if summary:row["description"]=summary
        day=known_dates[f.name] if f.name in known_dates else date_value(p.meta.get("article:published_time") or p.date)
        if day:row["date"]=day
        articles.append(row)
    # Legacy writing is a frozen archive; the only active editorial index is EBR.
    manifest = folder / "archive" / "manifest.json"
    if site == "east-bengal-renaissance" and manifest.exists():
        known = {row["url"] for row in articles}
        articles.extend(row for row in json.loads(manifest.read_text(encoding="utf-8")) if row["url"] not in known)
    articles.sort(key=lambda x:x.get("date",""),reverse=True)
    (folder/"article-index.json").write_text(json.dumps(articles,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    ET.register_namespace("atom","http://www.w3.org/2005/Atom")
    rss=ET.Element("rss",version="2.0");channel=ET.SubElement(rss,"channel")
    for tag,text in [("title",name),("link",f"{ORIGIN}/{site}/"),("description",description),("language","bn")]:ET.SubElement(channel,tag).text=text
    ET.SubElement(channel,"{http://www.w3.org/2005/Atom}link",href=f"{ORIGIN}/{site}/feed.xml",rel="self",type="application/rss+xml")
    for row in articles:
        item=ET.SubElement(channel,"item")
        for tag in ("title","link","guid"):
            node=ET.SubElement(item,tag);node.text=row["title"] if tag=="title" else row["url"]
            if tag=="guid":node.set("isPermaLink","true")
        if row.get("description"):ET.SubElement(item,"description").text=row["description"]
        if row.get("date"):
            day=datetime.fromisoformat(row["date"]).replace(tzinfo=timezone.utc)
            ET.SubElement(item,"pubDate").text=format_datetime(day,usegmt=True)
    ET.indent(rss)
    ET.ElementTree(rss).write(folder/"feed.xml",encoding="utf-8",xml_declaration=True)
    print(f"{site}: {len(articles)} indexed articles")
if __name__=="__main__":
    for site,(name,description) in SITES.items():write_index(site,name,description)
