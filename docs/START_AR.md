# التشغيل والمناقشة
افتح الفولدر الذي يحتوي app.py و .git مباشرة. نفذ python app.py ثم ثبت pytest بالأمر python -m pip install -r requirements.txt ثم python -m pytest -v. لاستعراض بيانات تجريبية اختر Import supplier CSV ثم samples/supplier.csv.

## Git
نفذ git status ثم git log --oneline --graph --all ثم git branch ثم git tag. لا تنفذ git init مجددا: التاريخ موجود. الأوامر الفعلية ونتائجها في git-commands.txt وconflict.txt. لعرض الفرق بين الإصدار الأول والإصلاح: git diff v1.0 v1.1 -- inventory.py. لعرض commit: git show v1.1. لرفع المشروع أنشئ repository فارغ باسم stockflow-maintenance ثم:
```
git remote add origin https://github.com/YOUR_USERNAME/stockflow-maintenance.git
git push -u origin main
git push origin --all
git push origin --tags
```
استبدل YOUR_USERNAME باسم حسابك. اضبط اسمك وبريدك للـ commits المستقبلية فقط باستخدام git config user.name و git config user.email. لا تغير التاريخ لإخفاء مصدره.

## تطبيق الست Sessions
1. الصيانة: corrective إصلاح كمية سالبة؛ adaptive دعم صيغة المورد؛ perfective البحث؛ preventive فصل التحقق والاختبارات. Regression: إعادة تشغيل الاختبارات القديمة.
2. Git: working directory ثم staging ثم commit. Git محلي، GitHub يستضيف المستودع.
3. diff قبل staging، diff --staged بعده. restore يحذف تعديل غير staged (احذر)، restore --staged يلغي staging فقط، revert يسجل commit عكسي.
4. branch خط تطوير؛ merge يدمجه. fast-forward في fix/validation؛ three-way في feature/search؛ conflict حقيقي في settings.py بسبب تغيير السطر نفسه. جمعنا العنوانين وأزلنا markers وشغلنا الاختبارات.
5. PyTest يكتشف test_*.py و test_*؛ Arrange Act Assert؛ F فشل assertion، E خطأ في setup أو execution حسب السياق. استخدم python -m pytest -v أو -x أو tests/test_inventory.py.
6. fixtures بيانات جديدة لكل اختبار، parametrize نفس المنطق بمدخلات متنوعة، raises يتأكد من الاستثناء الصحيح. حالات الاختبار مرتبطة بالمتطلبات في README.

## تدريب شخصي
اعمل branch جديدة من main، عدل عنوان البرنامج، افحص diff، stage ثم diff --staged، commit، ارجع main واعمل merge. جرب اختباراً يفشل في فرع منفصل ثم أصلحه. لا تعدل الملفات أثناء وجود عمل غير محفوظ. عند المناقشة اشرح بنفسك ما حدث ولا تدّع أنك كتبت وحدك تاريخ النموذج الجاهز.
