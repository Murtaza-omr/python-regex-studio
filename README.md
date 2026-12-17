<p align="center"><img src="assets/banner.svg" alt="Python Regex Studio" width="100%"></p>

# 🔎 استوديو التعابير النمطية ببايثون | Python Regex Studio

[![Live Demo](https://img.shields.io/badge/Live%20Demo-جرّب%20الآن-0284c7?style=for-the-badge)](https://murtaza-omr.github.io/python-regex-studio/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776ab?style=for-the-badge&logo=python&logoColor=white)](regex_lab.py)

**بالعربي:** اختبر نمط Python regex فعلياً على نصّك: شرح كل رمز، تطابقات مظللة وجدول مجموعات، استخراج وتصدير CSV/JSON، استبدال بصيغة `re.sub`، مكتبة 14 نمطاً مختبراً (بريد، موبايل عراقي، IPv4، UUID، مبلغ بالدينار…)، توليد كود بايثون جاهز، واختبارات وحدة `fullmatch` تُنزَّل كملف pytest. أدوات مثل regex101 وPythex منتشرة في أمريكا وأوروبا ونادرة بالعربي؛ هذا الاستوديو يقدّمها بواجهة عربية RTL وإنجليزية، بلوحة تحكم حية ومساعد **صابونة AI** 🔴.

**English:** Test a Python regex for real on your own text: token-by-token explanation, highlighted matches with a groups table, CSV/JSON extraction, `re.sub`-style substitution, a library of 14 tested patterns (email, Iraqi mobile, IPv4, UUID, IQD amounts…), ready Python code generation, and `fullmatch` unit tests downloadable as a pytest file. Tools like regex101 and Pythex are everywhere in the US/Europe and rare in Arabic; this studio brings them in Arabic RTL + English, with a live dashboard and the **Sabouna AI** assistant 🔴.

## ▶️ المعاينة الحية | Live preview
https://murtaza-omr.github.io/python-regex-studio/

## 📦 المستودع | Repository
https://github.com/Murtaza-omr/python-regex-studio

## ✨ الميزات الحقيقية | Real features
- **مطابقة حية حقيقية**: كل تطابق ومجموعة وموضع محسوب من نمطك ونصّك أثناء الكتابة — لا نتائج مكتوبة سلفاً.
- **صيغ بايثون الخاصة**: `(?P<name>...)` و`(?P=name)` و`\A` و`\Z` ووضع `x` المطوّل تُحوَّل بأمان لمحرك المتصفح مع تنبيهات صريحة عند أي اختلاف (المجموعات الذرية، `\d` اليونيكود…).
- **لوحة تحكم بارزة**: عدد التطابقات، تغطية النص، مجموعات الالتقاط، متوسط الطول، زمن مطابقة مقاس فعلياً، درجة خطر تراجع كارثي إرشادية بأسبابها، توزيع أطوال، كثافة كل سطر، وسجل أحداث.
- **شرح رمزاً رمزاً**: محلّل حقيقي لبنية النمط يشرح كل مجموعة وكمّية وبديل بالعربي والإنجليزي.
- **استخراج وتصدير**: CSV وJSON وTXT لكل التطابقات والمجموعات، ورفع ملفات نصية/سجلات.
- **استبدال `re.sub`**: بصيغة `\1` و`\g<name>` مع عدّ فعلي للاستبدالات.
- **مكتبة أنماط**: 14 نمطاً مع تحقق فوري بمطابقة كاملة.
- **كود بايثون مولّد**: `finditer`/استخراج/`subn`/`fullmatch` بنفس نمطك وأعلامك، نسخ أو تنزيل.
- **اختبارات وحدة**: حالات يجب/يجب ألا يطابق، تُفحص فعلياً وتُنزَّل كملف pytest.
- **قياس أداء ×50** بوسيط زمن حقيقي، و**سكربت CLI حقيقي** `regex_lab.py` بمكتبة قياسية فقط.
- **صابونة AI** 🔴: كرة حمراء بعينين تتبعان مؤشرك، تجيب عن مشروعك وتطابقاتك محلياً، والأسئلة العامة من خادم صابونة.
- ثنائي اللغة عربي RTL / English LTR، تصميم زجاجي حديث بأنيميشن خفيف، يعمل على الهاتف، وبياناتك تبقى على جهازك.

- **Real live matching**: every match, group and index computed from your pattern and text as you type — no canned results.
- **Python-specific syntax**: `(?P<name>...)`, `(?P=name)`, `\A`, `\Z` and verbose `x` mode converted safely for the browser engine, with explicit notes on any difference (atomic groups, Unicode `\d`…).
- **Prominent dashboard**: match count, text coverage, capture groups, average length, measured matching time, heuristic catastrophic-backtracking risk with reasons, length histogram, per-line density and an event log.
- **Token-by-token explanation**: a real pattern-structure parser explains every group, quantifier and alternative in Arabic and English.
- **Extract & export**: CSV, JSON and TXT of all matches and groups; upload text/log files.
- **`re.sub` substitution**: `\1` and `\g<name>` syntax with a real substitution count.
- **Pattern library**: 14 patterns with instant fullmatch validation.
- **Generated Python code**: `finditer`/extract/`subn`/`fullmatch` with your exact pattern and flags, copy or download.
- **Unit tests**: should/shouldn't-match cases checked for real, downloadable as pytest.
- **×50 benchmark** with a real median time, and a **real CLI** `regex_lab.py`, stdlib only.
- **Sabouna AI** 🔴: red ball whose eyes follow your pointer; answers project/match questions locally, general ones via the Sabouna server.
- Bilingual Arabic RTL / English LTR, modern glass design with light animation, phone friendly, your data stays on your device.

## 🧭 طريقة الاستخدام | How to use
1. افتح رابط المعاينة واكتب نمط بايثون، ثم الصق نصّك (أو ارفع ملفاً أو جرّب مثالاً).
2. راجع لوحة التحكم: التطابقات والتغطية ودرجة الخطر أولاً.
3. اقرأ شرح النمط رمزاً رمزاً وجدول المجموعات، وعدّل حتى يطابق قصدك.
4. صدّر النتائج CSV/JSON من تبويب الاستخراج، أو استبدل من تبويب الاستبدال.
5. انسخ كود بايثون المولّد، وأضف حالات اختبار ونزّلها pytest قبل الاعتماد بالإنتاج.

1. Open the live preview, write a Python pattern, then paste your text (or upload a file / try a sample).
2. Read the dashboard first: matches, coverage and risk score.
3. Read the token explanation and groups table; adjust until it matches your intent.
4. Export CSV/JSON from the Extract tab, or substitute from the Replace tab.
5. Copy the generated Python code, add test cases and download them as pytest before production use.

## 🐍 سطر الأوامر | Command line
```bash
python3 regex_lab.py --sample
python3 regex_lab.py --pattern '[\w.]+@[\w-]+\.[a-z]{2,}' --file notes.txt
python3 regex_lab.py --pattern '(?P<user>[\w.]+)@(?P<host>[\w.]+)' --text 'a@b.com' --json out.json
python3 regex_lab.py --pattern '\d+' --text 'a1 b22' --replace '<\g<0>>'
python3 regex_lab.py --pattern '07[3-9]\d{8}' --validate 07701234567
python3 regex_lab.py --pattern '\d{4}-\d{2}-\d{2}' --should 2026-12-17 --shouldnt 17-12-2026
python3 regex_lab.py --pattern '\w+' --file big.log --benchmark 50 --csv matches.csv
```

رموز الخروج: 0 = ناجح/كل الفحوصات سليمة، 1 = فشل تحقق أو حالة اختبار، 2 = خطأ استخدام أو نمط.
Exit codes: 0 = ok / all checks passed, 1 = a validation or test failed, 2 = usage or pattern error.

## ⚠️ حدود صريحة | Honest limits
المطابقة بالمتصفح تتم بمحركه بعد تحويل صيغ بايثون الخاصة؛ فروق دقيقة تبقى ممكنة (مثل `\d` مع الأرقام العربية-الهندية، أو المجموعات الذرية في بايثون 3.11+). اختبر النمط النهائي دائماً بـ`regex_lab.py` على جهازك قبل الإنتاج. درجة الخطر إرشادية من بنية النمط، وليست قياساً.
Browser matching runs on the browser engine after converting Python-specific syntax; subtle differences remain possible (e.g. `\d` with Arabic-Indic digits, atomic groups in Python 3.11+). Always verify the final pattern with `regex_lab.py` locally before production. The risk score is a structural heuristic, not a measurement.

---
**المبرمج مرتضى · Programmer Mortada** — مشروع من البرنامج اليومي للمشاريع الحقيقية.
A real daily-program project by **Programmer Mortada · المبرمج مرتضى**.
