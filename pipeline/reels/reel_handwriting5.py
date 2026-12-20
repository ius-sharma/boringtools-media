"""handwriting5 (20 Dec 2026, 2:00 PM): G5 variation, HINGLISH, question family.
handwriting3 ("Apni handwriting se sharam aati hai? Same.", 18 Dec, hinglish) reached 119 views in ~38 h = 6.6x the 20 Dec median (18).
Mirror: the student who can't read their own handwriting. Voice sped up 1.07x. See hw_common.py for proof sources."""
from hw_common import *

_T = Words("handwriting5")
T, DUR, R = build("handwriting5",
    hook1=[("Apna", -0.34), ("likha", _T("likha") - 0.1), ("khud", _T("khud") - 0.1)],
    hook2=[("nahi", _T("nahi") - 0.1), ("padh", _T("padh") - 0.1), ("paate?", _T("paate") - 0.1)],
    tool1=[("Bas", _T("Bas")), ("type", _T("type")), ("karo,", _T("karo"))],
    tool2=[("neat", _T("neat")), ("handwritten", _T("handwritten")), ("page", _T("page")), ("ready.", _T("ready"))],
    close=dict(kick=_T("Text"),
               send=[("Ye", _T("Ye")), ("us", _T("us")), ("dost", _T("dost")), ("ko", _T("ko")), ("bhejo", _T("bhejo"))],
               cb="jo aisa hai.", cb_t=_T("jo"), if_t=_T("Agar"),
               if_words=[("Agar", _T("Agar")), ("ye", _T("ye", 2)), ("tum", _T("tum")), ("ho,", _T("ho"))]),
    hinglish=True)

if __name__ == "__main__":
    R.cli("handwriting5")
