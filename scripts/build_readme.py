"""Rebuild README.md and every lessons/*/README.md from course.json.
Run after adding a video link, the playlist or the trailer to course.json:  python scripts/build_readme.py"""
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "course.json"), encoding="utf-8"))
K = C["links"]
MOD = {m["module"]: m for m in C["modules"]}
DESC = {
    "captions.en.srt": "the lesson's English captions",
    "prompt-templates.txt": "the prompts used in the lesson, as templates to fill in",
}


def nice(d):
    d = date.fromisoformat(d)
    return f"{d:%a} {d.day} {d:%b %Y}"


def video(l, rel=""):
    return f"[watch]({l['youtube']})" if l["youtube"] else f"out {nice(l['release'])}"


def links(prefix=""):
    out = [f"- **Course page:** {K['course_page']}",
           f"- **Tool Desk (current tools and prices):** {K['course_page']}tool-desk/",
           f"- **Watch on YouTube:** {K['playlist'] or K['channel']}" + ("" if K["playlist"] else " (The Bearded AI Guy; the course playlist link goes here at launch)")]
    if K["trailer"]:
        out.append(f"- **Trailer:** {K['trailer']}")
    out += [f"- **The book:** *Learn AI Filmmaking* (BPB), {K['book']}",
            f"- **Earlier series:** seven prompts, seven films, {K['seven_films']} ([repo]({K['seven_films_repo']}))"]
    return "\n".join(out)


top = [f"# {C['title']}: the course files",
       "",
       "A free video course on YouTube. You make one short film of your own, 45 to 60 seconds, from logline to premiere, using AI at every stage: "
       "writing, boards, generation, editing, sound, effects, colour and release. You direct; AI does the work you direct.",
       "",
       "> Models make shots. You make the film.",
       "",
       "This repository holds the files for every lesson: the prompt templates, worksheets, cost sheets, practice clips and the captions. "
       "Each lesson's video description links to its folder here.",
       "",
       f"**The videos** are on YouTube, and each lesson's video, captions and files can be downloaded from the [course page]({K['course_page']}) on the day it's released.",
       "",
       links(),
       "",
       "## The schedule",
       "",
       f"{len(C['lessons'])} lessons, one a day at 9:00 a.m. Mountain (16:00 UTC), from {nice(min(l['release'] for l in C['lessons']))} "
       f"to {nice(max(l['release'] for l in C['lessons']))}. Lesson 0.2 is released last but belongs at the start.",
       "",
       "## What you need",
       "",
       "- An AI assistant and the free version of DaVinci Resolve.",
       "- Optional: DaVinci Resolve Studio ($295, one-time). Its MCP connection lets your assistant edit, composite and grade in Resolve. The course shows both routes.",
       "- Generation credits: roughly $25-45 on the budget path, $100-170 on the standard path.",
       "",
       "## The lessons",
       ""]
for m in sorted(MOD):
    ls = sorted([l for l in C["lessons"] if l["module"] == m], key=lambda l: int(l["lesson"].split(".")[1]))
    top += [f"### Module {m}: {MOD[m]['name']}", "", f"*You make:* {MOD[m]['you_make']}.", "",
            "| Lesson | Title | Video | Files |", "|---|---|---|---|"]
    for l in ls:
        n = len([f for f in l["files"] if f != "captions.en.srt"])
        files = f"[{n} file{'s' if n != 1 else ''} + captions](lessons/{l['folder']}/)" if n else (
            f"[captions](lessons/{l['folder']}/)" if l["files"] else "coming")
        top += [f"| {l['lesson']} | {l['title']} | {video(l)} | {files} |"]
    top += [""]
top += ["## Using these files",
        "",
        "The prompt templates and worksheets are yours to use in your own films. Please don't republish the course itself as your own.",
        "The example films (No Quarter, Point Last Seen, Liability, Show and Tell, Burnout, Seventh in Line and The Traveler) are original and AI-made.",
        "",
        "Copyright 2026 Micheal Lanham.",
        ""]
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(top))

for l in C["lessons"]:
    m = MOD[l["module"]]
    body = [f"# {l['lesson']} {l['title']}", "",
            f"Lesson {l['lesson']} of **{C['title']}**, Module {l['module']}: {m['name']}.", "",
            f"- **Video:** {l['youtube'] or 'released ' + nice(l['release']) + ' on ' + (K['playlist'] or K['channel'])}",
            f"- **Download the video:** from the [course page]({K['course_page']}) on its release day",
            f"- **All lessons:** [the course files](../../README.md) · [course page]({K['course_page']})", ""]
    if l["files"]:
        body += ["## Files", ""]
        for f in l["files"]:
            d = DESC.get(os.path.basename(f))
            body += [f"- [`{f}`]({f.replace(' ', '%20')})" + (f": {d}" if d else "")]
        body += [""]
    else:
        body += ["The files arrive with the lesson.", ""]
    open(os.path.join(ROOT, "lessons", l["folder"], "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(body))
print("README.md and", len(C["lessons"]), "lesson pages written")
