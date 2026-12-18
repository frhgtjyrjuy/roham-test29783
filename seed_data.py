# -*- coding: utf-8 -*-
"""
دیتای نمونه دوزبانه - Seed Corpus
این صفحات از ابتدا ایندکس می‌شوند تا موتور جستجو بدون خزش هم کار کند.
"""

SEED_DOCS = [
    # ---------------- فارسی ----------------
    {
        'title': 'هوش مصنوعی چیست؟ | تعریف، تاریخچه و کاربردها',
        'url': 'https://fa.wikipedia.org/wiki/هوش_مصنوعی',
        'lang': 'fa',
        'content': (
            'هوش مصنوعی (Artificial Intelligence) به ماشین‌هایی گفته می‌شود که می‌توانند کارهایی را انجام دهند که معمولاً نیازمند هوش انسانی است. '
            'این کارها شامل یادگیری، استدلال، درک زبان، تشخیص تصویر و تصمیم‌گیری می‌شود. تاریخچه هوش مصنوعی به دهه ۱۹۵۰ برمی‌گردد، زمانی که آلن تورینگ و جان مک‌کارتی بنیان‌های این علم را گذاشتند. '
            'امروزه هوش مصنوعی در زندگی روزمره ما نقش پررنگی دارد؛ از دستیارهای صوتی مثل سیری و گوگل اسیستنت گرفته تا سیستم‌های پیشنهاد فیلم در نتفلیکس و تشخیص چهره در گوشی‌های هوشمند. '
            'یادگیری ماشین و یادگیری عمیق دو زیرشاخه مهم هوش مصنوعی هستند که با استفاده از داده‌های زیاد، الگوها را یاد می‌گیرند. '
            'کاربردهای هوش مصنوعی بسیار گسترده است: پزشکی و تشخیص بیماری، خودروهای خودران، ترجمه خودکار، چت‌بات‌های پشتیبانی مشتری، و حتی خلق آثار هنری. '
            'با پیشرفت پردازنده‌ها و افزایش حجم داده‌ها، هوش مصنوعی هر روز قدرتمندتر می‌شود و آینده فناوری را شکل می‌دهد.'
        ),
    },
    {
        'title': 'زبان برنامه‌نویسی پایتون | آموزش و معرفی',
        'url': 'https://fa.wikipedia.org/wiki/پایتون_(زبان_برنامه‌نویسی)',
        'lang': 'fa',
        'content': (
            'پایتون یکی از محبوب‌ترین زبان‌های برنامه‌نویسی در جهان است که در سال ۱۹۹۱ توسط گیدو ون راسوم ساخته شد. پایتون زبانی ساده، خوانا و چندمنظوره است که برای ساخت وب‌سایت، تحلیل داده، هوش مصنوعی، خودکارسازی و حتی ساخت بازی استفاده می‌شود. '
            'سینتکس ساده پایتون باعث شده یادگیری آن برای تازه‌کارها آسان باشد. کتابخانه‌های قدرتمندی مثل جنگو و فلاسک برای توسعه وب، نامپای و پانداس برای علم داده، و تنسورفلو و پای‌تورچ برای هوش مصنوعی وجود دارد. '
            'پایتون روی همه سیستم‌عامل‌ها اجرا می‌شود و جامعه بزرگی از برنامه‌نویس‌ها دارد. شرکت‌های بزرگی مثل گوگل، فیسبوک و نتفلیکس از پایتون در محصولات خود استفاده می‌کنند. '
            'اگر می‌خواهید برنامه‌نویسی را شروع کنید، پایتون یکی از بهترین انتخاب‌هاست. برای شروع کافی است مفاهیم پایه مثل متغیر، حلقه، شرط و تابع را یاد بگیرید و سپس تمرین کنید.'
        ),
    },
    {
        'title': 'موتور جستجوی گوگل چگونه کار می‌کند؟',
        'url': 'https://fa.wikipedia.org/wiki/جستجوی_گوگل',
        'lang': 'fa',
        'content': (
            'گوگل هر روز میلیاردها صفحه وب را خزش و ایندکس می‌کند. خزنده گوگل که گوگل‌بات نام دارد، لینک‌های صفحات را دنبال می‌کند و محتوای آن‌ها را می‌خواند. سپس این صفحات در ایندکس گوگل ذخیره می‌شوند. '
            'وقتی شما چیزی را جستجو می‌کنید، الگوریتم گوگل صدها عامل را بررسی می‌کند تا بهترین و مرتبط‌ترین نتایج را در کسری از ثانیه نشان دهد. مهم‌ترین عوامل رتبه‌بندی شامل کیفیت محتوا، ارتباط کلمات کلیدی، سرعت صفحه، تجربه کاربری در موبایل و اعتبار لینک‌های ورودی است. '
            'گوگل از هوش مصنوعی و یادگیری ماشین برای فهم بهتر منظور کاربر استفاده می‌کند؛ مثلاً سیستم رنک‌برین و برت که معنای جمله را درک می‌کنند. '
            'هدف نهایی گوگل این است که کاربر در کمترین زمان به پاسخ درست برسد. به همین دلیل نتایج جستجو شامل پاسخ مستقیم، نقشه، تصویر و ویدیو هم می‌شود.'
        ),
    },
    {
        'title': 'تاریخچه اینترنت | از ARPANET تا امروز',
        'url': 'https://fa.wikipedia.org/wiki/اینترنت',
        'lang': 'fa',
        'content': (
            'اینترنت بزرگ‌ترین شبکه کامپیوتری جهان است که میلیاردها دستگاه را به هم متصل می‌کند. ریشه اینترنت به پروژه ARPANET در دهه ۱۹۶۰ در آمریکا برمی‌گردد که برای ارتباط بین دانشگاه‌ها و مراکز تحقیقاتی ساخته شد. '
            'در سال ۱۹۸۹ تیم برنرز-لی در CERN وب جهانی (World Wide Web) را اختراع کرد و اینترنت به سرعت گسترش یافت. پروتکل TCP/IP ستون فقرات اینترنت است و آدرس‌های IP و DNS راه پیدا کردن دستگاه‌ها را فراهم می‌کنند. '
            'امروزه اینترنت در همه جنبه‌های زندگی نقش دارد: آموزش، تجارت، سرگرمی، ارتباطات و دولت الکترونیک. بیش از پنج میلیارد نفر در جهان به اینترنت دسترسی دارند. '
            'فناوری‌هایی مثل فیبر نوری، اینترنت ماهواره‌ای و شبکه 5G سرعت و پوشش اینترنت را هر روز بهتر می‌کنند. آینده اینترنت با هوش مصنوعی، اینترنت اشیا و واقعیت مجازی شکل می‌گیرد.'
        ),
    },
    {
        'title': 'شهر تهران | پایتخت ایران',
        'url': 'https://fa.wikipedia.org/wiki/تهران',
        'lang': 'fa',
        'content': (
            'تهران پایتخت و پرجمعیت‌ترین شهر ایران است که در شمال کشور و در دامنه رشته‌کوه البرز قرار دارد. برج میلاد با ارتفاع ۴۳۵ متر نماد مدرن تهران است و کاخ گلستان، موزه ملی ایران و بازار بزرگ تهران از جاذبه‌های تاریخی آن هستند. '
            'تهران مرکز سیاسی، اقتصادی و فرهنگی ایران است و دانشگاه تهران، دانشگاه صنعتی شریف و دانشگاه امیرکبیر از مهم‌ترین دانشگاه‌های آن هستند. '
            'آب‌وهوای تهران چهار فصل است؛ زمستان‌های سرد و برفی و تابستان‌های گرم و خشک. آلودگی هوا یکی از چالش‌های مهم تهران است که با طرح ترافیک و توسعه مترو با آن مقابله می‌شود. '
            'متروی تهران یکی از شلوغ‌ترین متروهای جهان است و هر روز میلیون‌ها مسافر را جابه‌جا می‌کند. پارک ملت، پارک ساعی و باغ گیاه‌شناسی از فضاهای سبز مهم تهران هستند.'
        ),
    },
    {
        'title': 'تاریخ ایران باستان | از مادها تا ساسانیان',
        'url': 'https://fa.wikipedia.org/wiki/تاریخ_ایران_باستان',
        'lang': 'fa',
        'content': (
            'تاریخ ایران باستان با دولت ماد در قرن هفتم پیش از میلاد آغاز شد و با کوروش بزرگ و تأسیس شاهنشاهی هخامنشی به اوج رسید. هخامنشیان با ساختن تخت جمشید، پاسارگاد و جاده شاهی، یکی از بزرگ‌ترین امپراتوری‌های جهان باستان را بنا کردند. '
            'پس از حمله اسکندر مقدونی، دوره سلوکیان و سپس اشکانیان آغاز شد. اشکانیان بیش از چهار قرن بر ایران حکومت کردند و در برابر روم ایستادگی کردند. ساسانیان آخرین سلسله ایران باستان بودند که فرهنگ و هنر ایرانی را به اوج رساندند و طاق کسری و دانشگاه جندی‌شاپور از یادگارهای آن‌هاست. '
            'ایران باستان در علم، پزشکی، نجوم و معماری پیشرو بود و میراث آن هنوز در جهان زنده است. منشور کوروش به عنوان نخستین منشور حقوق بشر شناخته می‌شود.'
        ),
    },
    {
        'title': 'فوتبال در ایران | تاریخچه و تیم ملی',
        'url': 'https://fa.wikipedia.org/wiki/تیم_ملی_فوتبال_ایران',
        'lang': 'fa',
        'content': (
            'فوتبال محبوب‌ترین ورزش در ایران است و تیم ملی فوتبال ایران یکی از قدرت‌های آسیا محسوب می‌شود. ایران سه بار قهرمان جام ملت‌های آسیا شده و در جام جهانی فوتبال حضور داشته است. '
            'باشگاه‌های پرسپولیس و استقلال پرطرفدارترین تیم‌های ایران هستند و دربی تهران یکی از مهم‌ترین مسابقات فوتبال آسیا است. ورزشگاه آزادی با ظرفیت بیش از ۷۸ هزار نفر بزرگ‌ترین ورزشگاه ایران است. '
            'علی دایی، علی کریمی و مهدی طارمی از ستاره‌های فوتبال ایران هستند که در لیگ‌های اروپایی هم بازی کرده‌اند. لیگ برتر فوتبال ایران از سال ۱۳۸۰ به صورت حرفه‌ای برگزار می‌شود. '
            'فوتبال زنان در ایران نیز در سال‌های اخیر پیشرفت زیادی کرده و تیم ملی زنان ایران در مسابقات آسیایی حضور دارد.'
        ),
    },
    {
        'title': 'یادگیری ماشین چیست؟ | راهنمای کامل',
        'url': 'https://fa.wikipedia.org/wiki/یادگیری_ماشین',
        'lang': 'fa',
        'content': (
            'یادگیری ماشین (Machine Learning) شاخه‌ای از هوش مصنوعی است که به کامپیوترها امکان می‌دهد بدون برنامه‌نویسی صریح، از داده‌ها یاد بگیرند. به جای اینکه برای هر کار قانون بنویسیم، الگوریتم با دیدن مثال‌های زیاد، الگو را پیدا می‌کند. '
            'یادگیری ماشین سه نوع اصلی دارد: یادگیری با نظارت (مثل طبقه‌بندی ایمیل به اسپم و غیراسپم)، یادگیری بدون نظارت (مثل خوشه‌بندی مشتریان) و یادگیری تقویتی (مثل آموزش ربات برای بازی). '
            'کاربردهای یادگیری ماشین شامل تشخیص چهره، پیشنهاد محصول در فروشگاه‌های اینترنتی، پیش‌بینی قیمت سهام، تشخیص بیماری از روی عکس و ترجمه خودکار است. '
            'برای شروع یادگیری ماشین باید با پایتون، ریاضیات و آمار آشنا باشید و با کتابخانه‌هایی مثل سایکیت‌لرن تمرین کنید.'
        ),
    },
    {
        'title': 'امنیت سایبری | چگونه از خودمان محافظت کنیم؟',
        'url': 'https://fa.wikipedia.org/wiki/امنیت_سایبری',
        'lang': 'fa',
        'content': (
            'امنیت سایبری به مجموعه روش‌هایی گفته می‌شود که از اطلاعات و سیستم‌های کامپیوتری در برابر حمله، سرقت و آسیب محافظت می‌کند. با گسترش اینترنت، تهدیدهای سایبری مثل ویروس، باج‌افزار، فیشینگ و هک هر روز بیشتر می‌شوند. '
            'برای محافظت از خودتان در فضای مجازی، رمزهای عبور قوی و متفاوت برای هر حساب بسازید و احراز هویت دومرحله‌ای را فعال کنید. نرم‌افزارها و سیستم‌عامل را همیشه به‌روز نگه دارید و روی لینک‌های مشکوک کلیک نکنید. '
            'فیشینگ یکی از رایج‌ترین حمله‌هاست که با ساختن ایمیل یا سایت جعلی، رمز عبور شما را می‌دزدد. شرکت‌ها و دولت‌ها هم برای امنیت سایبری از فایروال، رمزنگاری و آموزش کارکنان استفاده می‌کنند. '
            'امنیت سایبری فقط کار متخصصان نیست؛ هر کاربر اینترنتی باید اصول آن را بداند.'
        ),
    },
    {
        'title': 'شبکه‌های اجتماعی | فرصت‌ها و تهدیدها',
        'url': 'https://fa.wikipedia.org/wiki/شبکه_اجتماعی',
        'lang': 'fa',
        'content': (
            'شبکه‌های اجتماعی مثل اینستاگرام، تلگرام، واتس‌اپ و ایکس (توییتر سابق) زندگی میلیون‌ها نفر را تغییر داده‌اند. این شبکه‌ها امکان ارتباط سریع با دوستان و خانواده، اشتراک‌گذاری عکس و ویدیو، و دسترسی به اخبار را فراهم می‌کنند. '
            'کسب‌وکارها هم از شبکه‌های اجتماعی برای تبلیغات و فروش استفاده می‌کنند و اینستاگرام به یکی از مهم‌ترین ابزارهای بازاریابی دیجیتال تبدیل شده است. '
            'اما شبکه‌های اجتماعی تهدیدهایی هم دارند: اعتیاد به گوشی، کاهش تمرکز، اخبار جعلی، نقض حریم خصوصی و مقایسه خود با دیگران که می‌تواند به افسردگی منجر شود. '
            'استفاده سالم از شبکه‌های اجتماعی یعنی مدیریت زمان، عدم اشتراک‌گذاری اطلاعات شخصی حساس و دنبال کردن منابع معتبر. تعادل بین زندگی واقعی و مجازی کلید سلامت روان است.'
        ),
    },
    {
        'title': 'آموزش برنامه‌نویسی | از کجا شروع کنیم؟',
        'url': 'https://fa.wikipedia.org/wiki/برنامه‌نویسی',
        'lang': 'fa',
        'content': (
            'یادگیری برنامه‌نویسی یکی از بهترین مهارت‌های دنیای امروز است و بازار کار بسیار خوبی دارد. برای شروع برنامه‌نویسی، اول باید یک زبان را انتخاب کنید؛ پایتون برای شروع عالی است، جاوااسکریپت برای وب و جاوا و کاتلین برای موبایل. '
            'مسیر یادگیری برنامه‌نویسی شامل یادگیری مفاهیم پایه مثل متغیر، شرط، حلقه و تابع است، سپس ساخت پروژه‌های کوچک و تمرین مداوم. منابع رایگان زیادی مثل یوتیوب، سایت‌های آموزشی و دوره‌های آنلاین وجود دارد. '
            'برنامه‌نویس‌ها می‌توانند در حوزه‌های مختلفی کار کنند: توسعه وب، ساخت اپ موبایل، هوش مصنوعی، علم داده، بازی‌سازی و امنیت سایبری. '
            'مهم‌ترین نکته در یادگیری برنامه‌نویسی، تمرین و ساختن پروژه است؛ فقط خواندن کافی نیست. از امروز شروع کنید و هر روز کمی تمرین کنید.'
        ),
    },
    {
        'title': 'اقتصاد دیجیتال | تجارت در دنیای اینترنت',
        'url': 'https://fa.wikipedia.org/wiki/اقتصاد_دیجیتال',
        'lang': 'fa',
        'content': (
            'اقتصاد دیجیتال به فعالیت‌های اقتصادی گفته می‌شود که بر پایه فناوری‌های دیجیتال و اینترنت انجام می‌شود. فروشگاه‌های اینترنتی، پرداخت آنلاین، تبلیغات دیجیتال و کسب‌وکارهای آنلاین بخش‌های اصلی اقتصاد دیجیتال هستند. '
            'در ایران فروشگاه‌هایی مثل دیجی‌کالا و اسنپ، اقتصاد دیجیتال را متحول کرده‌اند و میلیون‌ها نفر هر روز به صورت آنلاین خرید می‌کنند. '
            'بازاریابی دیجیتال شامل سئو (بهینه‌سازی برای موتور جستجو)، تبلیغات در گوگل و اینستاگرام، بازاریابی محتوایی و ایمیل مارکتینگ است. '
            'اقتصاد دیجیتال فرصت‌های شغلی زیادی ایجاد کرده است: برنامه‌نویس، طراح وب، متخصص سئو، تولیدکننده محتوا و مدیر شبکه‌های اجتماعی. '
            'آینده اقتصاد دیجیتال با هوش مصنوعی، بلاک‌چین و تجارت الکترونیک شکل می‌گیرد و هر کسب‌وکاری باید حضور آنلاین داشته باشد.'
        ),
    },
    {
        'title': 'انرژی خورشیدی | آینده انرژی جهان',
        'url': 'https://fa.wikipedia.org/wiki/انرژی_خورشیدی',
        'lang': 'fa',
        'content': (
            'انرژی خورشیدی از نور و گرمای خورشید تولید می‌شود و یکی از پاک‌ترین و تجدیدپذیرترین منابع انرژی است. پنل‌های خورشیدی با تبدیل نور خورشید به برق، برق خانه‌ها و کارخانه‌ها را تأمین می‌کنند. '
            'ایران به دلیل آفتاب زیاد، پتانسیل بالایی برای انرژی خورشیدی دارد و در بسیاری از مناطق جنوبی کشور می‌توان نیروگاه خورشیدی ساخت. '
            'هزینه ساخت پنل خورشیدی در سال‌های اخیر بسیار کم شده و در بسیاری از کشورها ارزان‌تر از برق شبکه است. انرژی خورشیدی آلودگی هوا ایجاد نمی‌کند و به کاهش تغییرات اقلیمی کمک می‌کند. '
            'با پیشرفت باتری‌ها، ذخیره انرژی خورشیدی برای شب هم ممکن شده است. آینده انرژی جهان به سمت خورشیدی، بادی و سایر انرژی‌های تجدیدپذیر است.'
        ),
    },
    {
        'title': 'کتاب و کتابخوانی | فواید مطالعه',
        'url': 'https://fa.wikipedia.org/wiki/کتاب',
        'lang': 'fa',
        'content': (
            'کتابخوانی یکی از بهترین عادت‌هایی است که می‌تواند زندگی انسان را تغییر دهد. مطالعه باعث افزایش دانش، تقویت حافظه، کاهش استرس و بهبود تمرکز می‌شود. کتاب‌های خوب مثل رمان، کتاب‌های علمی و کتاب‌های خودیاری، دید انسان را باز می‌کنند. '
            'در ایران نویسندگانی مثل صادق هدایت، جلال آل‌احمد و هوشنگ ابتهاج آثار ماندگاری خلق کرده‌اند. کتاب‌های خارجی مثل آثار تولستوی، داستایوفسکی و جی‌کی رولینگ هم در ایران محبوب هستند. '
            'امروزه کتاب‌های الکترونیک و کتاب صوتی دسترسی به کتاب را آسان‌تر کرده‌اند و اپلیکیشن‌هایی مثل طاقچه و فیدیبو کتابخانه بزرگی در گوشی شما هستند. '
            'برای عادت کتابخوانی، هر روز فقط ۲۰ دقیقه مطالعه کنید و کتابی را انتخاب کنید که به آن علاقه دارید. کتاب بهترین دوست انسان است.'
        ),
    },
    {
        'title': 'سینمای ایران | تاریخچه و فیلم‌های ماندگار',
        'url': 'https://fa.wikipedia.org/wiki/سینمای_ایران',
        'lang': 'fa',
        'content': (
            'سینمای ایران یکی از قدیمی‌ترین و مهم‌ترین سینماهای جهان است. اولین فیلم ایرانی در سال ۱۳۰۹ ساخته شد و سینمای ایران در دهه‌های بعد با فیلم‌هایی از کارگردانانی مثل عباس کیارستمی، اصغر فرهادی و جعفر پناهی در جهان درخشید. '
            'فیلم «جدایی نادر از سیمین» اصغر فرهادی برنده جایزه اسکار بهترین فیلم خارجی شد و افتخار بزرگی برای سینمای ایران بود. کیارستمی با فیلم‌هایی مثل «خانه دوست کجاست؟» و «طعم گیلاس» به یکی از مهم‌ترین فیلمسازان جهان تبدیل شد. '
            'جشنواره فیلم فجر مهم‌ترین رویداد سینمایی ایران است که هر سال در تهران برگزار می‌شود. سینمای ایران با وجود محدودیت‌ها، همواره داستان‌های انسانی و عمیق روایت کرده است. '
            'امروزه سینمای ایران با پلتفرم‌های نمایش آنلاین مثل فیلیمو و نماوا به خانه‌های مردم آمده است.'
        ),
    },
    {
        'title': 'آموزش زبان انگلیسی | روش‌های مؤثر یادگیری',
        'url': 'https://fa.wikipedia.org/wiki/زبان_انگلیسی',
        'lang': 'fa',
        'content': (
            'یادگیری زبان انگلیسی برای تحصیل، کار و سفر ضروری است و زبان انگلیسی پرکاربردترین زبان جهان است. برای یادگیری زبان انگلیسی باید هر چهار مهارت را تقویت کنید: خواندن، نوشتن، شنیدن و صحبت کردن. '
            'روزانه ۳۰ دقیقه تمرین، تماشای فیلم با زیرنویس انگلیسی، گوش دادن به پادکست و صحبت کردن با افراد انگلیسی‌زبان بهترین روش‌هاست. '
            'یادگیری لغات جدید با فلش‌کارت و استفاده از آن‌ها در جمله، سرعت پیشرفت شما را چند برابر می‌کند. گرامر را هم باید قدم‌به‌قدم و با تمرین یاد بگیرید، نه فقط با خواندن. '
            'آزمون آیلتس و تافل برای تحصیل در خارج از کشور لازم است و آمادگی برای آن‌ها نیازمند تمرین مستمر است. '
            'مهم‌ترین نکته: از اشتباه کردن نترسید؛ صحبت کردن مهم‌تر از کامل بودن است. هر روز کمی تمرین کنید و پیشرفت می‌کنید.'
        ),
    },
    {
        'title': 'سلامت و تغذیه سالم | راهنمای کامل',
        'url': 'https://fa.wikipedia.org/wiki/تغذیه_سالم',
        'lang': 'fa',
        'content': (
            'تغذیه سالم پایه سلامت بدن و ذهن است. رژیم غذایی سالم باید شامل میوه، سبزیجات، غلات کامل، پروتئین و آب کافی باشد و از فست‌فود، نوشابه و غذاهای پرچرب و پرنمک کم شود. '
            'ورزش منظم مثل پیاده‌روی، دویدن و یوگا به همراه تغذیه سالم، از بیماری‌های قلبی، دیابت و چاقی پیشگیری می‌کند. خواب کافی (۷ تا ۸ ساعت) هم برای سلامت ضروری است. '
            'ویتامین‌ها و مواد معدنی موجود در غذاهای طبیعی، سیستم ایمنی بدن را تقویت می‌کنند. آب خوردن کافی در طول روز، پوست و کلیه‌ها را سالم نگه می‌دارد. '
            'سلامت روان هم به اندازه سلامت جسمی مهم است؛ مدیتیشن، وقت گذراندن با خانواده و دوری از استرس به سلامت روان کمک می‌کند. '
            'به یاد داشته باشید: پیشگیری بهتر از درمان است و سبک زندگی سالم، بهترین داروست.'
        ),
    },
    {
        'title': 'سفر به اصفهان | شهر نصف جهان',
        'url': 'https://fa.wikipedia.org/wiki/اصفهان',
        'lang': 'fa',
        'content': (
            'اصفهان با لقب «نصف جهان» یکی از زیباترین شهرهای ایران است که به خاطر معماری اسلامی، پل‌های تاریخی و باغ‌های زیبا شهرت دارد. میدان نقش جهان با مسجد شیخ لطف‌الله، مسجد امام و عالی‌قاپو، قلب اصفهان است و در فهرست میراث جهانی یونسکو ثبت شده است. '
            'پل‌های سی‌وسه‌پل و خواجو روی رودخانه زاینده‌رود از نمادهای اصفهان هستند. کاخ چهلستون و باغ‌های تاریخی اصفهان هم از جاذبه‌های دیدنی آن هستند. '
            'صنایع دستی اصفهان مثل میناکاری، خاتم‌کاری و قلم‌زنی در جهان مشهور است و بازار قیصریه پر از صنایع دستی زیباست. '
            'غذاهای سنتی اصفهان مثل بریانی، قورمه‌سبزی و گز اصفهان هم بسیار محبوب است. بهترین زمان سفر به اصفهان بهار و پاییز است که هوا معتدل و دلنشین است.'
        ),
    },
    # ---------------- English ----------------
    {
        'title': 'What is Artificial Intelligence? | Definition, History and Uses',
        'url': 'https://en.wikipedia.org/wiki/Artificial_intelligence',
        'lang': 'en',
        'content': (
            'Artificial intelligence (AI) is the ability of machines to perform tasks that typically require human intelligence, such as learning, reasoning, understanding language, and recognizing images. '
            'The history of AI goes back to the 1950s, when Alan Turing and John McCarthy laid the foundations of the field. Today AI is everywhere: voice assistants like Siri, recommendation systems on Netflix, and face recognition on smartphones. '
            'Machine learning and deep learning are the two most important branches of AI that learn patterns from large amounts of data. '
            'Applications of AI are endless: medicine and disease diagnosis, self-driving cars, automatic translation, customer service chatbots, and even creating art. '
            'As processors get faster and data grows, AI becomes more powerful every day and shapes the future of technology.'
        ),
    },
    {
        'title': 'Python Programming Language | Tutorial and Guide',
        'url': 'https://en.wikipedia.org/wiki/Python_(programming_language)',
        'lang': 'en',
        'content': (
            'Python is one of the most popular programming languages in the world, created by Guido van Rossum in 1991. Python is simple, readable, and versatile, used for web development, data analysis, artificial intelligence, automation, and even game development. '
            'Its simple syntax makes it easy for beginners to learn. Powerful libraries like Django and Flask for web development, NumPy and Pandas for data science, and TensorFlow and PyTorch for AI make Python extremely powerful. '
            'Python runs on all operating systems and has a huge community of developers. Big companies like Google, Facebook, and Netflix use Python in their products. '
            'If you want to start programming, Python is one of the best choices. Start with basics like variables, loops, conditions, and functions, then practice by building projects.'
        ),
    },
    {
        'title': 'How Does Google Search Work?',
        'url': 'https://en.wikipedia.org/wiki/Google_Search',
        'lang': 'en',
        'content': (
            'Google crawls and indexes billions of web pages every day. Googlebot, the Google crawler, follows links between pages and reads their content. These pages are then stored in the Google index. '
            'When you search for something, the Google algorithm checks hundreds of factors to show the best and most relevant results in a fraction of a second. The most important ranking factors include content quality, keyword relevance, page speed, mobile experience, and the authority of incoming links. '
            'Google uses artificial intelligence and machine learning to better understand what users mean, such as the RankBrain system and BERT, which understand the meaning of sentences. '
            'Google\'s ultimate goal is to get users to the right answer as fast as possible. That is why search results also include direct answers, maps, images, and videos.'
        ),
    },
    {
        'title': 'History of the Internet | From ARPANET to Today',
        'url': 'https://en.wikipedia.org/wiki/History_of_the_Internet',
        'lang': 'en',
        'content': (
            'The Internet is the largest computer network in the world, connecting billions of devices. Its roots go back to the ARPANET project in the 1960s in the United States, built to connect universities and research centers. '
            'In 1989, Tim Berners-Lee at CERN invented the World Wide Web, and the Internet spread rapidly. The TCP/IP protocol is the backbone of the Internet, and IP addresses and DNS help devices find each other. '
            'Today the Internet plays a role in every aspect of life: education, business, entertainment, communication, and e-government. More than five billion people around the world have access to the Internet. '
            'Technologies like fiber optics, satellite Internet, and 5G networks make the Internet faster and more accessible every day. The future of the Internet is shaped by AI, the Internet of Things, and virtual reality.'
        ),
    },
    {
        'title': 'Machine Learning Explained | A Complete Guide',
        'url': 'https://en.wikipedia.org/wiki/Machine_learning',
        'lang': 'en',
        'content': (
            'Machine learning is a branch of artificial intelligence that allows computers to learn from data without explicit programming. Instead of writing rules for every task, the algorithm finds patterns by seeing many examples. '
            'Machine learning has three main types: supervised learning (like classifying email as spam or not spam), unsupervised learning (like clustering customers), and reinforcement learning (like training a robot to play a game). '
            'Applications of machine learning include face recognition, product recommendations in online stores, stock price prediction, disease detection from images, and automatic translation. '
            'To start learning machine learning, you need Python, mathematics, and statistics, and you can practice with libraries like scikit-learn.'
        ),
    },
    {
        'title': 'Cybersecurity Basics | How to Protect Yourself Online',
        'url': 'https://en.wikipedia.org/wiki/Cybersecurity',
        'lang': 'en',
        'content': (
            'Cybersecurity is the practice of protecting information and computer systems from attack, theft, and damage. As the Internet grows, cyber threats like viruses, ransomware, phishing, and hacking increase every day. '
            'To protect yourself online, create strong and unique passwords for every account and enable two-factor authentication. Keep your software and operating system up to date and do not click on suspicious links. '
            'Phishing is one of the most common attacks, using fake emails or websites to steal your password. Companies and governments use firewalls, encryption, and employee training for cybersecurity. '
            'Cybersecurity is not only for experts; every Internet user should know its principles.'
        ),
    },
    {
        'title': 'Climate Change | Causes, Effects and Solutions',
        'url': 'https://en.wikipedia.org/wiki/Climate_change',
        'lang': 'en',
        'content': (
            'Climate change refers to long-term shifts in temperatures and weather patterns. Human activities, especially burning fossil fuels like coal, oil, and gas, are the main cause of climate change today. '
            'The effects of climate change include rising sea levels, more extreme weather, droughts, floods, and melting glaciers. These changes threaten food production, water supplies, and ecosystems around the world. '
            'Solutions include switching to renewable energy like solar and wind power, reducing waste, planting trees, and improving energy efficiency. '
            'Governments and scientists around the world are working together through agreements like the Paris Agreement to limit global warming. Every person can help by reducing energy use and making sustainable choices.'
        ),
    },
    {
        'title': 'Space Exploration | History and Future',
        'url': 'https://en.wikipedia.org/wiki/Space_exploration',
        'lang': 'en',
        'content': (
            'Space exploration is the investigation of outer space using spacecraft and telescopes. The space race between the United States and the Soviet Union led to the first satellite, Sputnik, in 1957 and the first human on the Moon, Neil Armstrong, in 1969. '
            'The International Space Station, launched in 1998, is a home for astronauts from many countries conducting scientific experiments. '
            'Today private companies like SpaceX are making space travel cheaper and more frequent, with reusable rockets and plans for Mars missions. '
            'Space exploration gives us satellite communication, GPS navigation, weather forecasting, and new technologies. The future of space exploration may include permanent bases on the Moon and Mars.'
        ),
    },
    {
        'title': 'World History | Major Events and Civilizations',
        'url': 'https://en.wikipedia.org/wiki/World_history',
        'lang': 'en',
        'content': (
            'World history covers the major events, civilizations, and turning points that shaped humanity. Ancient civilizations like Mesopotamia, Egypt, Greece, and Rome laid the foundations of law, philosophy, and engineering. '
            'The Middle Ages saw the rise of Islamic civilization, which preserved and advanced science, mathematics, and medicine. The Renaissance in Europe brought art, science, and humanism back to life. '
            'The Industrial Revolution in the 18th century transformed economies and societies with steam power and factories. The 20th century brought two world wars, the invention of computers and the Internet, and the space age. '
            'Understanding world history helps us understand the present and prepare for the future. Every civilization contributes something to the story of humanity.'
        ),
    },
    {
        'title': 'Healthy Eating | Guide to a Balanced Diet',
        'url': 'https://en.wikipedia.org/wiki/Healthy_diet',
        'lang': 'en',
        'content': (
            'Healthy eating is the foundation of a healthy body and mind. A balanced diet should include fruits, vegetables, whole grains, protein, and enough water, while reducing fast food, soda, and foods high in fat and salt. '
            'Regular exercise like walking, running, and yoga, together with healthy eating, prevents heart disease, diabetes, and obesity. Getting enough sleep (7 to 8 hours) is also essential for health. '
            'Vitamins and minerals in natural foods strengthen the immune system. Drinking enough water during the day keeps your skin and kidneys healthy. '
            'Mental health is just as important as physical health; meditation, spending time with family, and avoiding stress help mental health. Remember: prevention is better than cure.'
        ),
    },
    {
        'title': 'Learning a New Language | Effective Methods',
        'url': 'https://en.wikipedia.org/wiki/Language_learning',
        'lang': 'en',
        'content': (
            'Learning a new language is essential for study, work, and travel. To learn a language effectively, you must practice all four skills: reading, writing, listening, and speaking. '
            'Thirty minutes of daily practice, watching movies with subtitles, listening to podcasts, and speaking with native speakers are the best methods. '
            'Learning new words with flashcards and using them in sentences multiplies your progress. Grammar should also be learned step by step with practice, not just by reading. '
            'Tests like IELTS and TOEFL are needed for studying abroad, and preparing for them requires constant practice. '
            'The most important tip: do not be afraid of mistakes; speaking is more important than being perfect. Practice a little every day and you will improve.'
        ),
    },
    {
        'title': 'Solar Energy | The Future of Energy',
        'url': 'https://en.wikipedia.org/wiki/Solar_power',
        'lang': 'en',
        'content': (
            'Solar energy is produced from the light and heat of the sun and is one of the cleanest and most renewable energy sources. Solar panels convert sunlight into electricity to power homes and factories. '
            'Many sunny regions have great potential for solar energy, and solar power plants can be built in deserts and sunny areas. '
            'The cost of solar panels has dropped dramatically in recent years and in many countries is cheaper than grid electricity. Solar energy creates no air pollution and helps fight climate change. '
            'With better batteries, storing solar energy for the night is now possible. The future of energy is moving toward solar, wind, and other renewable sources.'
        ),
    },
    {
        'title': 'Football History | The World\'s Most Popular Sport',
        'url': 'https://en.wikipedia.org/wiki/History_of_association_football',
        'lang': 'en',
        'content': (
            'Football (soccer) is the most popular sport in the world, played by millions of people in every country. The modern game was codified in England in 1863, and the first FIFA World Cup was held in 1930 in Uruguay. '
            'The World Cup is the biggest sporting event on Earth, watched by billions of people. Legendary players like Pelé, Diego Maradona, Lionel Messi, and Cristiano Ronaldo have become global icons. '
            'Football clubs like Real Madrid, Barcelona, Manchester United, and Bayern Munich have huge fan bases around the world. '
            'Women\'s football has grown rapidly in recent decades, with the Women\'s World Cup attracting millions of viewers. Football brings people together across cultures and languages.'
        ),
    },
    {
        'title': 'Books and Reading | Benefits of Reading',
        'url': 'https://en.wikipedia.org/wiki/Book',
        'lang': 'en',
        'content': (
            'Reading books is one of the best habits that can change a person\'s life. Reading increases knowledge, strengthens memory, reduces stress, and improves focus. Good books, from novels to science and self-help, open the mind. '
            'Great authors like Shakespeare, Jane Austen, and J.K. Rowling have created works that are read all over the world. '
            'Today e-books and audiobooks make books more accessible, and apps bring a huge library to your phone. '
            'To build a reading habit, read just 20 minutes a day and choose a book you enjoy. A book is a person\'s best friend.'
        ),
    },
    {
        'title': 'Travel Guide to Paris | The City of Light',
        'url': 'https://en.wikipedia.org/wiki/Paris',
        'lang': 'en',
        'content': (
            'Paris, the capital of France, is known as the City of Light and is one of the most visited cities in the world. The Eiffel Tower, built in 1889, is the symbol of Paris and attracts millions of visitors every year. '
            'The Louvre Museum, home to the Mona Lisa, is the most visited museum in the world. Notre-Dame Cathedral, the Champs-Élysées avenue, and the Seine River are other famous landmarks. '
            'Paris is also famous for its art, fashion, food, and culture. French cuisine, from croissants to fine dining, is celebrated worldwide. '
            'The best time to visit Paris is spring and autumn, when the weather is mild and the city is beautiful. Paris is a dream destination for travelers from every country.'
        ),
    },
    {
        'title': 'Economics Basics | How Economies Work',
        'url': 'https://en.wikipedia.org/wiki/Economics',
        'lang': 'en',
        'content': (
            'Economics is the study of how people, businesses, and governments make choices about money and resources. The basic economic problem is scarcity: resources are limited, but human wants are unlimited. '
            'Supply and demand determine prices in a market economy. When demand for a product rises and supply stays the same, prices go up. Governments influence the economy through taxes, spending, and interest rates set by central banks. '
            'Key economic indicators include GDP (gross domestic product), inflation, unemployment, and interest rates. '
            'Understanding economics helps us make better personal and business decisions and understand news about jobs, prices, and growth. The digital economy, with e-commerce and online services, is now a major part of the global economy.'
        ),
    },
    {
        'title': 'Music History | From Ancient Times to Today',
        'url': 'https://en.wikipedia.org/wiki/Music',
        'lang': 'en',
        'content': (
            'Music is one of the oldest forms of human expression, found in every culture in the world. Ancient civilizations used music in religious ceremonies and celebrations thousands of years ago. '
            'Classical music from composers like Beethoven, Mozart, and Bach is still performed in concert halls today. In the 20th century, jazz, rock, pop, and hip-hop transformed popular music. '
            'Today music is available everywhere through streaming services like Spotify and YouTube, and anyone can create and share music from home. '
            'Music affects emotions, memory, and even learning. Listening to music can reduce stress and improve mood. Music truly is the universal language of humanity.'
        ),
    },
    {
        'title': 'Photography Tips | How to Take Better Photos',
        'url': 'https://en.wikipedia.org/wiki/Photography',
        'lang': 'en',
        'content': (
            'Photography is the art and science of capturing images with light. Good photography is about light, composition, and timing. The golden hour, just after sunrise and before sunset, gives the most beautiful natural light. '
            'The rule of thirds is a simple composition technique that makes photos more balanced and interesting. '
            'Today everyone has a powerful camera in their smartphone, and apps make editing easy. But the best camera is the one you have with you. '
            'Practice is the key to better photography: take photos every day, study great photographers, and experiment with angles and light. A good photo tells a story in a single moment.'
        ),
    },
]
