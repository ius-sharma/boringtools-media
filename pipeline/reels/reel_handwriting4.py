"""handwriting4 (19 Dec 2026, 2:00 PM): G5 variation, english, question family.
handwriting2 ("Can't read your own notes? Same.", 18 Dec) reached 116 views in ~19 h = 6.1x the 19 Dec median (19).
Mirror: the student who hides their notes from friends. Voice sped up 1.05x. See hw_common.py for proof sources."""
from hw_common import *

_T = Words("handwriting4")
T, DUR, R = build("handwriting4",
    hook1=[("Hiding", -0.34), ("your", _T("your") - 0.1), ("notes", _T("notes") - 0.1)],
    hook2=[("from", _T("from") - 0.1), ("friends?", _T("friends") - 0.1)],
    tool1=[("Paste", _T("Paste")), ("your", _T("your", 2)), ("text,", _T("text"))],
    tool2=[("get", _T("get")), ("a", _T("a")), ("neat", _T("neat")), ("handwritten", _T("handwritten")), ("page.", _T("page"))],
    close=dict(kick=_T("Text", 2),
               send=[("Send", _T("Send")), ("this", _T("this")), ("to", _T("to", 3)), ("someone", _T("someone"))],
               cb="like this.", cb_t=_T("like"), if_t=_T("If"),
               if_words=[("If", _T("If")), ("it's", _T("it's")), ("you,", _T("you"))]))

if __name__ == "__main__":
    R.cli("handwriting4")
