patch_python({ name = "^string$" }, function(_, path, source)
  print("[LanguageFallback] patching " .. path)
  return source .. [==[

import Scrap
_lf_game = Scrap

def _lf_load_english():
    table = {}
    for path in ("Language/English.txt", "../Language/English.txt"):
        try:
            f = open(path, "r")
        except IOError:
            continue
        try:
            for line in f.readlines():
                pos = find(line, "\t")
                if pos > 0:
                    value = line[pos+1:]
                    while value[-1:] == "\n" or value[-1:] == "\r":
                        value = value[:-1]
                    table[lower(line[:pos])] = value
        finally:
            f.close()
        return table
    _lf_game.Print("[LanguageFallback] Cannot read Language/English.txt\n")
    return table

_lf_english = None

def _lf_lookup(key):
    global _lf_english
    if not key:
        return ""

    text = _lf_game._lf_original(key)

    if text:
        return text

    folded = lower(key)

    if _lf_english is None:
        _lf_english = _lf_load_english()

    text = _lf_english.get(folded, "")

    if text:
        return text

    if folded[:8] == "credits_" or folded[:8] == "station_":
        return ""

    return "[" + key + "]"

if not hasattr(_lf_game, "_lf_original"):
    _lf_game._lf_original = _lf_game.GetLangStr

_lf_game.GetLangStr = _lf_lookup
_lf_game.Print("[LanguageFallback] installed (exact lookup)\n")
]==]
end)
