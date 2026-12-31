# سایت رزومه‌ی علی و مهرشاد

https://notaliranjbar.github.io/ali-mehrshad/

**تغییر متن:** فایل `source/build.py` را عوض کنید، نه فایل‌های HTML را؛ آن‌ها از روی همین ساخته می‌شوند. ظاهر در `source/site.css` و رفتار صفحه در `source/site.js` است.

```
cd source/model && npm install && cd ../..
python source/build.py
```

بعد تغییرها را روی شاخه‌ی `main` بفرستید. سایت یکی دو دقیقه بعد به‌روز می‌شود.

**شخصیت‌های سه‌بعدی:** `source/model/people.js` و `scene.js`. بعد از تغییر، `sh source/model/shot.sh` را اجرا کنید (به Git Bash و Chrome نیاز دارد).

**جمله‌ای که هر کدام می‌گوید** (با زدن روی اسم یا خود شخصیت): `SAY` در `source/build.py`.

**عکس‌ها و لوگوها:** پوشه‌ی `a/`، با نام‌های `*-photo.webp` و `*-192.webp`. عکس محیط برنامه‌ها `*-screen.webp` است و نسخه‌ی بزرگ سه پروژه‌ی علی در `source/shots/`.

**متن نسخه‌ی چاپی (PDF):** بخش `paper` در `source/build.py`؛ پروژه‌ها و سابقه را خودش از همان متن سایت برمی‌دارد.
