import re
def plain(p, keep_marks=False):
    """Видимият текст на абзац: без тагове <v><l><u>, без @@N@@; интервалите са свити."""
    if keep_marks: s=re.sub(r'@@(\d+)@@',lambda m:'[л.'+m.group(1)+']',p)
    else: s=re.sub(r'@@\d+@@','',p)
    s=re.sub(r'</?[vlu]>','',s)
    return re.sub(r'\s+',' ',s).strip()
