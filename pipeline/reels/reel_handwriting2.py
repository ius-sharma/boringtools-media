"""handwriting2 (18 Dec 2026, 2:00 PM): G5 variation of "Hate your handwriting? Same." (question family), english.
Mirror: the student who can't read their own notes. Voice sped up 1.05x. See hw_common.py for proof sources."""
from hw_common import *

_T = Words("handwriting2")
T, DUR, R = build("handwriting2",
    hook1=[("Can't", -0.34), ("read", _T("read") - 0.1)],
    hook2=[("your", _T("your") - 0.1), ("own", _T("own") - 0.1), ("notes?", _T("notes") - 0.1)],
    tool1=[("Type", _T("Type")), ("it", _T("it")), ("once,", _T("once"))],
    tool2=[("get", _T("get")), ("a", _T("a")), ("neat", _T("neat")), ("handwritten", _T("handwritten")), ("page.", _T("page"))],
    close=dict(kick=_T("Text"),
               send=[("Send", _T("Send")), ("this", _T("this")), ("to", _T("to", 3)), ("someone", _T("someone"))],
               cb="like this.", cb_t=_T("like"), if_t=_T("If"),
               if_words=[("If", _T("If")), ("it's", _T("it's")), ("you,", _T("you"))]))

if __name__ == "__main__":
    R.cli("handwriting2")
