"""handwriting3 (18 Dec 2026, 7:30 PM): G5 variation of "Hate your handwriting? Same." (question family), HINGLISH (V4, 18-20 Dec block).
Mirror: "Apni handwriting se sharam aati hai? Same." Voice sped up 1.12x. See hw_common.py for proof sources."""
from hw_common import *

_T = Words("handwriting3")
T, DUR, R = build("handwriting3",
    hook1=[("Apni", -0.34), ("handwriting", _T("handwriting") - 0.1), ("se", _T("se") - 0.1)],
    hook2=[("sharam", _T("sharam") - 0.1), ("aati", _T("aati") - 0.1), ("hai?", _T("hai") - 0.1)],
    tool1=[("Bas", _T("Bas")), ("type", _T("type")), ("karo,", _T("karo"))],
    tool2=[("neat", _T("neat")), ("handwritten", _T("handwritten")), ("page", _T("page")), ("ready.", _T("ready"))],
    close=dict(kick=_T("Text"),
               send=[("Ye", _T("Ye")), ("us", _T("us")), ("dost", _T("dost")), ("ko", _T("ko")), ("bhejo", _T("bhejo"))],
               cb="jo aisa hai.", cb_t=_T("jo"), if_t=_T("Agar"),
               if_words=[("Agar", _T("Agar")), ("ye", _T("ye", 2)), ("tum", _T("tum")), ("ho,", _T("ho"))]),
    hinglish=True)

if __name__ == "__main__":
    R.cli("handwriting3")
