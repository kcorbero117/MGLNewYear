import html
import os
import math
import random
import streamlit as st

st.set_page_config(
    page_title="New Year 2027 • Access Terminal",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ==========================================
# DATA TEMAN
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FRIENDS = {
    # ABAH
    "abah": {
        "nama": "Ganendra",
        "codename": "ABAH JAPING",
        "alias": ["abah gahol", "bapak lu", "bapak lo", "bapak"],
        "photo": "ganendra.jpg", 
        "role": "Abah Gahol sepanjang masa",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Abah Terbaik Tahun Ini, Abahnya rumah yang gapernah mati itu"),
            ("SIGNATURE LINE", '"Duw, japing yok bosen gua"'),
            ("CORE MEMORY", "Tiba-tiba dapet daget di lebaran kapan tau"),
        ],
        "debrief": (
            "Abah, jujur gua sampai sekarang masih bersyukur banget bisa ketemu dan masih temenan sama lo sampai "
            "penghujung 2026 ini. Thank you udah selalu ada (walaupun lu ilang mulu kampret) tapi pas lu ada, lu selalu terbaik. Mau itu pas gua lagi receh, "
            "ngeluh nggak jelas, atau sekadar nemenin gabut. Abah, semoga semua hal baik "
            "yang lo kejar di tahun kemarin dan tahun depan pelan-pelan kejadian semua. Sehat terus, Bah. Lo mungkin selamanya abah gua."
        ),
        "objective": "Kurangin begadang, jaga kesehatan, wajib ngobrol lagi di 2027 dan jangan sampai hilang silaturahmi.",
        "toast_msg": "Mantap Bah! Good Luck di 2027, God Bless You.",
    },
    # YEVEN
    "yepeng": {
        "nama": "Yeven",
        "codename": "BONTOT LNGSOHT",
        "alias": ["bontot lngsoht", "yepen", "lui"],
        "photo": "yeven.jpg",
        "role": "Bontot LNGSOHT, Adek Louis, Temen ribut janit yang bikin gua pusing",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best and Only Maknae we ever wanted, member paling lantam tapi gemas di LNGSOHT"),
            ("SIGNATURE LINE", '"Kalian sayang gue ga sih? Udahlah abang-abang"'),
            ("CORE MEMORY", "Semua moment berkesan bagi abang tapi lo paling kocak kalau udah maksa gua bilang ily/sayang wkwkkw menurut gua thats nice"),
        ],
        "debrief": (
            "Yepeng alias Lui, banyak yang terjadi semenjak kita temenan di 2026 ini ya. Kayaknya gaperlu di detail kan apa aja yet I am sure we had gone through a lot. "
            "Di penghujung 2026 ini, abang mau bilang kalau gua sangat bangga sama lo. You had gone through shits and you still surviving. That's a lot, Louis Lim. And abang very proud. "
            "Lui, gua yakin di 2027 lu bakal punya banyak goals, dan gua mau bilang kalau gua bakal selalu ikut mengaminkan setiap mimpi lu, serta selalu berusaha membersamai lu "
            "di tahun yang baru nanti. Semoga semua yang akan lu kejar cepat tercapai. Semoga semua yang hanya angan-angan bisa jadi milik lu. Live longer, lui. Kita main-main lagi oke di 2027."
            ),
        "objective": "Kurangin begadang lu bocil, demen banget heran. Satu lagi, jaga kesehatan. Jangan mentang-mentang udah gedean jadi mau minum. Wajib terus ngobrol sama abang di 2027 oke?",
        "toast_msg": "Mantap, Bontot! Good Luck di 2027, God will always be with you as abang be with you.",
    },
    # ELECTRA
    "ele": {
        "nama": "Electra",
        "codename": "ADEK ELE",
        "alias": ["adek ele"],
        "photo": "electra.jpg",
        "role": "1st call buat gua setiap gua butuh insight wanita",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Ahyeon dan Best Socializer across all bases"),
            ("SIGNATURE LINE", '"Kopken atau Fore? Atau Momoyo ya abang?"'),
            ("CORE MEMORY", "Whenever gua mentok buat paham sesuatu, pasti gua tanyain ke lo walaupun jawabannya kadang nyeleneh tapi yaudahlah lo sangat berjasa gua akuin"),
        ],
        "debrief": (
        "Ele, gua sebenernya ga pinter nulis kata-kata yang bisa describe how you meant buat gua. Tapi gua mau bilang makasih karena udah paham wkwk maybe lo lah salah satu adek "
        "yang gua sangat syukuri untuk ketemu di 2026. Knowing you and your struggle, gua mau bilang kalau gua sangat bangga sama lu karena masih bertahan. 2026 def not an easy game for you "
        "and yet here you are. Nanti di 2027 pasti lu bakal ketemu tantangan lain, however gua yakin ele lu pasti bisa ngelewatinnya. Dan kalau lu gabisa, inget gua disini. Jangan malu buat "
        "sambat ke abang oke? Lu selamanya adek gua. Cheers to the better life, Electra, sebagai abang lu gua yakin you'll do great in your life. BIG BOOM."
        ),
        "objective": "Kurang-kurangin begadang yo, kurang-kurangin ngomong monyet juga. Pod lu jangan sampe kesentuh lagi. Selalu rajin buat jaga nenek dan terakhir semoga wishlist lu terutama buat lanjut kuliah bisa tercapai di 2027. Semangat oke?",
        "toast_msg": "Josjis, Ele! Good Luck di 2027, you'll gonna need it the most. May God be with you always.",
    },
    # CEJAR/MERION
    "cejar": {
        "nama": "Merion",
        "codename": "Cejar Mbelenek",
        "alias": ["mbelenek", "ayah", "konco kentel"],
        "photo": "cejar.jpg",
        "role": "Konco Kentel yang tanggal jadian pun samaan, best side kick, the ayah to my papi",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best SOBAT yang selalu bersemangat hidup"),
            ("SIGNATURE LINE", '"Menurut lu ego gua tinggi ga? atau tiba2 update abis jatoh"'),
            ("CORE MEMORY", "Tiba-tiba ngirim foto makanan sekali liat trus gua ledekin atau ga ya itu, update jatoh (heran jatoh mulu nih orang). Atau pas mau ganti gas malem-malem heboh betul itu wkwkw"),
        ],
        "debrief": (
        "Hola Sobat, we may not talk a lot these days karena lu kan sibuk ya but I still hope life treats you better and better everyday. Sebagai orang yang nemenin lu dari ngenes sampe "
        "kita sama-sama jadian, gua doain semoga hubungan lu selalu lancar. Semoga lu selalu happy oke. Kedepannya pasti ga bakal mudah apalagi lu hidupnya kayak di GTA, tapi gua harap lu tetap "
        "hidup. Jar, walau gua yakin lu suka ragu kita sekentel apa, tapi percaya dah theres shit gua share ke lo doang. Makadari itu, hidup lama-lama karena masih banyak makanan yang belom lu foto "
        "dan belom bikin gua enek. 2027 nanti gua harap semua keinginan lu, big and small, mulai terkabul jar. Lu deserved it. You truly deserve better life."
        ),
        "objective": "Ini paling penting, lu jangan lupa makan. Duit bisa dicari, tapi napas mesti dibarengin makanan. Hati-hati boi klo dijalan jangan suka tiba-tiba jatoh. Semangat terus buat 2027, Cejar Mblenek.",
        "toast_msg": "Jos, Jar! Good Luck di 2027, May God be with you always. You'll gonna get there someday so never give up.",
    },
    # AIKO
    "aiko": {
        "nama": "Chyréline",
        "codename": "AIKOHYUL",
        "alias": ["Aikohyul", "Narin Side", "Narin", "Nuarin"],
        "photo": "aiko.jpg",
        "role": "One and ONLY Narin Side",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best NARIN selalu Narin, jaya Narin dan Aiko dan Nuarin dan Narinh"),
            ("SIGNATURE LINE", '"Sini gue kenalin lu sama Narin sampe lu afal atau Dukung gue dan Ohyul, mig"'),
            ("CORE MEMORY", "Lu adalah orang pertama yang ngenalin gua ke Narin, dan selamanya gua akan ingat itu"),
        ],
        "debrief": (
        "Aiko yang selalu menyerukan #Aikohyul, jujur gua agak sedih pas lu bilang udh gatau mau ngobrol apa sama gua wkwkw cause theres a point where we ngobrol ngolor ngidul kan. However, "
        "even kalau lu gainget, gua akan selalu mengingat lu sebagai teman baik gua. 2027 bakal sama beratnya atau bahkan lebih berat dari 2026, ko. Tp sebagai teman lu, biarkan gua rooting for you yak. "
        "Gua harap setiap berasa susah atau berat, lu akan sejenak berhenti dan narik nafas panjang. We may not know eo irl but I am glad we are friends. Cheers to the better life that we'll each lead in 2027, Aiko."
        ),
        "objective": "Jangan begadang terus, makan yang betul, dan keep your chin up. Whatever may happen, will happened. So chill, sobat. You'll shine bright. Oke?",
        "toast_msg": "Josssss, Aiko! Good Luck di 2027, you'll gonna need it the most and may God be with you always.",
    },
    # JANITRA
    "janeet": {
        "nama": "Janitra/Wael",
        "codename": "Janeet",
        "alias": ["Janit", "Ja Nitra", "Wael"],
        "photo": "janitra.jpg",
        "role": "Good Morning Bot nya LNGSOHT, teman gua go dumb and dumber",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best WOOJIN for #LNGSOHT, Duta Pertemanan, Pilar RP LNGSHOT"),
            ("SIGNATURE LINE", '"MONYET LU atau Eh gua ada ide"'),
            ("CORE MEMORY", "Marhaba yaaa laser atau gunting? Wili salim sunat, brother gua dalam hal hunting jelly yang sampai sekarang belum jadi-jadi kita pesen"),
        ],
        "debrief": (
        "Mas Janeet Mas Janeet, wkwkwkw gimana ya gua mulainya. First of all, gua sangat sangat bersyukur ketemu lu di LNGSOHT dan gua berterima kasih lu selalu membersamai grup walaupun kami loyoan. "
        "Gua sempet liat di scf lu bilang seneng ketemu kita, nit best believe we too. Walaupun lu sering bgt ngeselin bagi gua, terutama kemalasan lu baca chat dan how lu gabisa cerita dengan bener, lu adalah "
        "salah satu adek berharga bagi gua. Now 2026 may be rough for you, esp how lu sering perlu check up so heres my wish for you: semoga 2027 lu sembuh total, nit. Lu deserved to be aktif and never to worry "
        "about anything. Knowing you has been a blessed nit (kalau ga mikirin percakapan aneh dan berak berak), and continuing to know you and mingle with LNGSOHT would be a blessings I would never trade. "
        "Live long, Janitra. Sebagai abang lu, gua akan coba untuk selalu membersamai lu."
        ),
        "objective": "Kurang-kurangin begadang, dan kepikiran ide di tengah malem yang bikin lu stres sendiri. Jangan sampe lupa buat fisio, nit. Gua akan berdoa buat kesehatan dan kebahagiaan lu. Semangat oke? 3 BIG BOOM buat janitra di 2027. BOOM BOOM BOOM.",
        "toast_msg": "Dua tiga pulau kelapa, preng. Males gua pantun. Intinya JOS. Selamat 2027 and May God Bless You.",
    },
    # NAITHEA
    "pacar janit": {
        "nama": "Naithea",
        "codename": "IPAR 1",
        "alias": ["nai", "bini janit"],
        "photo": "naithea.jpg",
        "role": "1st call kalau si janit tiba-tiba ilang, pawangnya",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Manusia tersabar, karena pacarnya aja model janit"),
            ("SIGNATURE LINE", '"BENCIII KAKAK MIGU"'),
            ("CORE MEMORY", "Tiga kata aja ya nai, soalnya belum sering ngobrol nih kita.. Sendal dan Pawang Janit"),
        ],
        "debrief": (
        "Naithea leigeee, ipar nya LNGSOHT dah ini. Nai gua tau lu kayaknya agak takut sama gua semenjak insiden yeon tapi jujur gua pun takut sama lu jadi yaudahlah ya kita anggap impas? Anw semoga apapun yang "
        "lu semogakan di 2027 ini bakal tercapai. Pun apapun yang belum tercapai di 2026 bisa segera tercapai di tahun ini. Sama kayak janit, gua bakal rooting for you, Ipar. Semoga dunia baik terus ke lu ya, Naithea. "
        "Dan mungkin last, semoga long without last sama janit. My prayers will be with you both so heres three BIG BOOM. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar terutama ke sobat gua si janitra itu, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers, Naithea.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Naithea, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # AYEL
    "ayel": {
        "nama": "Ayel",
        "codename": "bontot",
        "alias": ["bontot"],
        "photo": "ayel.jpg",
        "role": "Adek Nomor 1 yang gaakan terganti",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Manusia kuat, karena berhasil kuliah dan kerja dan ngedance dan keren"),
            ("SIGNATURE LINE", '"ABANGGGGGGGGGGG Ga kangen aku ya?"'),
            ("CORE MEMORY", "Semua tentang ayel berharga buat abang, gabisa nih ditulis satu aja wkwkwk pokoknya abang sangat senang jadi abang ayel"),
        ],
        "debrief": (
        "Ayel adek abang yang paling lama. Walaupun sekarang kita jarang banget ngobrol karena ayel sibuk dan abang sibuk, menurut abang ayel tetep tidak terganti. Dulu, setiap abang capek, "
        "kalau dapat chat ayel yang lucu pasti bakal bikin abang semangat. Sekarang kan ayel udah gede, udh bisa pacaran juga, abang titip pesan ini ya. Jaga diri ayel baik-baik. Abang yakin lu bisa "
        "jaga diri tapi gaada salahnya mengingatkan kan? Ayel, kalau ayel capek dan gatau bisa curhat kemana, abang ada disini. Selalu. Ayel tau kan semua akun abang, chat aja ya. Sama abang minta maaf semisal abang "
        "lama balasnya. Mungkin ini deh terakhir buat sekarang, my prayers will be with you, yel. So heres three BIG BOOM for luck. BOOM BOOM BOOM."
        ),
        "objective": "Ayel jangan begadang terus, jangan juga lupa makan karena ayel sibuk nugas dan ngedance. Ayel harus jaga kesehatan ya. Pokoknya di 2027 ayel harus lebih mantap lagi. Oke",
        "toast_msg": "JOSJISSS, ini baru adek gua. Good Luck di 2027, adek abang si bontot paling gemas. May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # LELEI
    "lelei": {
        "nama": "SAVEROZ",
        "codename": "Lelei",
        "alias": ["vinxen"],
        "photo": "saveroz.jpg",
        "role": "Salah satu penunggu grup ryullit yang selalu ada",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best energizer, karena setiap gua buka grup lelei selalu semangat bergaul (memotivasi)"),
            ("SIGNATURE LINE", '"Mimi kapan mau main you as khh song?"'),
            ("CORE MEMORY", "Walaupun gua gabisa pin point 1 core memory, tapi rasanya kalau buka grup gua selalu nyariin lu lei wkwkw"),
        ],
        "debrief": (
        "Leian aka lelei aka Saveroz. Ini dia broski kita ygy. Lei, 2026 banyak naik turunnya kan? tapi gua bangga lu masih disini lei. 2027 bakal lebih dar der dor gua yakin. But whatever that is, "
        "ketahuilah bahwa gua akan tetap berdoa yang terbaik buat lu. Lei, lu selalu keliatan happy dah di grup, gua harap betul happy ya? There aint much I can say tbh karena gua juga buka tipe yang berekspresi kayak Mael (shoutout), "
        "but the words I have would probably wishes for yor better life. So here's the last thing I would say for now. My prayers will be with you, brother, and heres three BIG BOOM for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke yuyit dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Lei.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Lei, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # JUPENG
    "jupeng": {
        "nama": "Juvan",
        "codename": "POPO",
        "alias": ["ppg", "juju", "popo", "royal44", "pepeng"],
        "photo": "juvan.jpg",
        "role": "penunggu gc ryullit yang siap menyapa semua orang",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Hugger, karena semua orang yang muncul di grup langsung ppg peluk"),
            ("SIGNATURE LINE", '"Mimi, ocun, sini ppg peluk cium"'),
            ("CORE MEMORY", "Rasanya kalau ada ppg lagi nimbrung, gua berasa nyantai gitu dah. Maybe ini ppg effect."),
        ],
        "debrief": (
        "Wassup popo side, peng ty lu udah selalu ada pas dulu gc sepi sampe kayaknya ngobrol emang cuma sama lu doang. Buang semua buruk2 2026 ya peng, doa gua akan menyertai lu. Thank you btw udh sabar "
        "menghadapi ke loading an gua wkwkw. Jujur, lu orang pertama di ryullit (setelah orion karena dia yg ngajak) yang gua ingat. Semoga di 2027 ini hidup lu makin lancar peng. You deserved it all, and best "
        "believe gua bakal jadi salah satu yang cheer for you, broski. Last thing I would say for now, My prayers will be with you, brother, and heres three BIG BOOM for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke yuyit dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Peng.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Peng, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # JEJE
    "jeje": {
        "nama": "Kheil",
        "codename": "JEJE",
        "alias": ["mbar nya apis"],
        "photo": "jeje.jpg",
        "role": "the ipin to apis's upin, kombo maut yang bikin gua sakit kepala",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Character Development, Jeje makin hari makin ekspresif"),
            ("SIGNATURE LINE", '"Seakan gue ga pernah baik ke lu aja, bang"'),
            ("CORE MEMORY", "Dari jaman dahulu kala, kalau lu sama apis udah berantem, nah itu jadi core memory gua saking ributnya"),
        ],
        "debrief": (
        "Jeje, thank you lu udah keren banget di 2026. This year too lu harus bisa semakin semangat. Apalagi lu banyak kan yang dikerjain (kayak yang lagi lu kerjain skrg starting with huruf k). "
        "Gua yakin lu suka skip makan, maka dari itu, semoga 2027 lu ga lupa/males lagi. Abang gabisa ngingetin lu terus je, tapi gua harap lu tetep bakal makan. Jangan fokus sama gelar doang, fokus sama diri lu "
        "oke? Apalagi ya, inget dah pokoknya gua nih bakal selalu ada membersamai lu. Just chat je, klo ga dibales mungkin rechat aja, call sekalian. Last thing I would say for now, My prayers will be with you, sister, and heres three BIG BOOM for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Jeje.",
        "toast_msg": "Mantap, Bontot! Good Luck di 2027, God will always be with you as abang be with you.",
    },
    # OGUM
    "ogum": {
        "nama": "Mmysery",
        "codename": "OGUM",
        "alias": ["mamah", "ibu"],
        "photo": "ogum.jpg",
        "role": "duta pertemanan yang punya scf yang mana tempat gua sambat",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Ohyul Niche (seneng kan lu?)"),
            ("SIGNATURE LINE", '"Kontol lu migel (ga ngerti knp lu seneng maki-maki gua)"'),
            ("CORE MEMORY", "Pas gua curhat kemarin wkwkw lu bener cocok jadi mamah mamah, gum. Thank you ya, mamah dedeh"),
        ],
        "debrief": (
        "Bu Ogum, life's been hard ya sama lu belakangan ini? Semoga di 2027 ini banyak kebaikan menyertai lu ya gum. Gua janji bakal jadi salah satu orang yang liatin lu bahagia. Thank you juga lu udah dengerin gua curhat "
        "and many things I may cant words. Ogum, kalau tahun lu berat, jangan lupa buat take a rest and step back buat nafas yo. Live long, gum, gua masih butuh scf lu wkwkwk. "
        "Last thing I would say for now, My prayers will be with you, brother, and heres three BIG BOOM for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Gum.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Gum, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # DEZER
    "dezer": {
        "nama": "Jasper",
        "codename": "DEZER",
        "alias": ["Jasper Nolan"],
        "photo": "dezer.jpg",
        "role": "Manusia paling kaga jelas, paling saru, bandar bokep yang gamau ngaku bandar",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Ngolor Ngidul Chatter, ngobrol sama lu kayak gaada pondasinya"),
            ("SIGNATURE LINE", '"Maksud lu apa binal binal"'),
            ("CORE MEMORY", "Banyak gua rasa core memory, walaupun kaga ada yang bener wkwkw udah lah ya dez kaga usah? dosa semua gua rasa"),
        ],
        "debrief": (
        "Wassup dez, percaya kaga lu satu-satunya james yang gua kenal? ya walaupun begitu gua rasa lu embodied beliau banget. Ngobrol sama lu asik dah selalu, walau saru mulu. Tapi di tahun baru ini, "
        "Buang semua buruk2 2026 ya dez. Kemana lu melangkah nanti, doa gua akan menyertai lu. You deserved it all, and best believe gua bakal jadi salah satu yang cheer for you, broski."
        "Last thing I would say for now, My prayers will be with you, brother, and heres three BIG BOOM for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Dez.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Dez, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # OWEN
    "owen": {
        "nama": "Owen Wendy Cagur",
        "codename": "Rue",
        "alias": ["owen og"],
        "photo": "owen.jpg",
        "role": "talker paling aktif di dunia ini, sing paling seneng ngetik 10+ bbc",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Talker, owen pokoknya kalau ngobrol topiknya ada segudang"),
            ("SIGNATURE LINE", '"WOY MIGUEL, Males lah gue, pengen disayang-sayang dah gue mig, etc"'),
            ("CORE MEMORY", "Banyak asli dahhh tapi gua paling inget lu sebagai owen OG, maybe lu selamanya bakal jadi owen di otak gua, wen."),
        ],
        "debrief": (
        "Wassup owen, thank you udah tetep temenan sama gua walaupun rasanya gua kayak ngajak ribut lu mulu. Plus, gua sekarang kan jarang diving tapi lu selalu membalas dengan semangat. Jujur "
        "walaupun gua ngomel balesnya tapi gua bersyukur lu talkative. Karena kalau kaga, kaga yakin kita masih temenan wen wkwkw. Buang semua buruk2 yang lu temuin di 2026 ya wen, doa gua akan menyertai lu selalu di tahun ini. "
        "Semoga di 2027 ini hidup lu makin lancar wen. You deserved it all, and best believe gua bakal jadi salah satu yang cheer for you, broski. Last thing I would say for now, "
        "My prayers will be with you, brother, and heres three BIG BOOM for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Owen.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Wen, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # AGOY
    "agoyang": {
        "nama": "Agoy",
        "codename": "OKAGOY",
        "alias": ["okagoy", "rafa", "jmin", "agoy", "goyang"],
        "photo": "agoy.jpg",
        "role": "The JMIN side to our KC side, goyang si woojin satu-satunya, manusia yang sering tuker kabar khh sama gua",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best KHH Informan, sing paling gercep tentang siapa yang kena skandal"),
            ("SIGNATURE LINE", '"BANG LIAT DAH, kata gua hari-hari cancel"'),
            ("CORE MEMORY", "Semua hal bersama lu memorable (anjay kena bos) ya pokoknya se sobat itu goy lu dan gua wkwkwk ibarat minsik harry jaman H1GHR"),
        ],
        "debrief": (
        "Wassup goyus goyang si orang ketiga dalam hubungan gua awowkwowko. Goy, hidup lu aman kan? gua ga masalah lu ga bales-bales gua asal lu aman irl. Soalnya apa? walau lu ngeselin tapi lu salah satu "
        "adek yang gua sayang (geli ga lu bacanya?) anw, buang semua buruk2 yang ada di 2026, goy. Dan tahun ini semangat, doa gua akan menyertai lu selalu. Semoga di 2027 ini hidup lu makin lancar yo goyus. You deserved it all, and best "
        "believe gua bakal jadi salah satu yang cheer for you, broski. Last thing I would say for now, My prayers will be with you, brother, and heres three BIG BOOM for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Agoy.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Goy, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # MEEMA
    "mima": {
        "nama": "Meema",
        "codename": "MEEMA",
        "alias": ["meema"],
        "photo": "meema.jpg",
        "role": "Ohyul imut yang kehadirannya per bulan sekali (lovingly)",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Survivor karena mima masih terus ada"),
            ("SIGNATURE LINE", '"Migel maaf ya mima baru balas lagi"'),
            ("CORE MEMORY", "Ini kayaknya mim, walaupun jarang ngobrol tapi kalau lu ga keliatan minimal sekali sebulan berasa ada yang kurang gitu"),
        ],
        "debrief": (
        "WMeema blue ah ini kawan gua yang udah lumayan lama banget kita kaga ngobrol real time. Mima , apakabar dah lu skrg wkwk gua kayaknya jarang banget ngobrol ke lu. Tapi mim, semua aman kan? Semoga kalau gaaman cepet aman oke. Gua tau lu orangnya suka ngepush but still jangan lupa istirahat mim. Youre gonna need it. Di 2027 ini gua harap semua yang lu pengenin tercapai cause lu deserve it. Semoga semua yang tadinya hanya angan2 bisa lu dapatkan. Three big boom for good luck, mim. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Meema.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Mim, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # BABA
    "baba": {
        "nama": "Bob",
        "codename": "BABA",
        "alias": ["bob"],
        "photo": "baba.jpg",
        "role": "orang tua penunggu cupang yang siap sedia bantuin anaknya kalau dibutuhin",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best BABA of The Year"),
            ("SIGNATURE LINE", '"Baba habis melakukan hal konyol"'),
            ("CORE MEMORY", "Anything with baba is a core memory, cause I'm glad I'm still your son."),
        ],
        "debrief": (
        "Baba, pertama gua mau makasih karena lu masih nerima gua sebagai anak after ur breakup. Jujur makin kesini gua makin berasa kayak anak betulan sama lu hahaha. Ba, kalau 2026 berat buat lu, gua harap 2027 jadi jauh lebih ringan ya ba. You deserve to be happy, Baba. And I'm really glad that I met you in this world and still to be your kid to this day. Kalau nanti hari lu berat, inget gua bakal ada disini ya ba. Nanti gua ajak ngobrol ttg cupang dan hal lainnya, apa aja asal buat lu happy."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Baba.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Ba, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # JOSE (Louis)
    "jose": {
        "nama": "Lim Louis",
        "codename": "JOSE",
        "alias": ["jose louis", "bokem"],
        "photo": "jose.jpg",
        "role": "adek yang dateng kalau lagi mau usil doang",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Usil of the Year"),
            ("SIGNATURE LINE", '"Bang, lu sekarang kok begini? (padahal dia yang kaga bales2)"'),
            ("CORE MEMORY", "Ingatan gua bersama lu stuck di LNGSHIT, RIP, tapi yaudahlah semoga lu masih ingat gua jo"),
        ],
        "debrief": (
        "Wassup Jose, ini dia Lim Louis pertama yg gua kenal. Jo, semua aman kan? Semoga kalau gaaman cepet aman jo. Gua tau lu orangnya suka ngepush but still jangan lupa istirahat ya jo. Youre gonna need it. Di 2027 ini gua harap semua yang lu pengenin tercapai cause lu deserve it. Semoga semua yang tadinya hanya angan2 bisa lu dapatkan. Three big boom for good luck, Jo. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Jose.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Jo, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # MARIA
    "maria": {
        "nama": "maria",
        "codename": "BUNDA MARIA",
        "alias": ["bunda", "bunda maria", "bjiwoo", "biji wowo"],
        "photo": "maria.jpg",
        "role": "teman dengan muka yang selalu berubah (alias lu ga konsisten)",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best FACE SWAP (ganti muka mulu buset bingung dah gua)"),
            ("SIGNATURE LINE", '"(tiba tiba muncul dengan akun baru dan muka baru) mig ini gua"'),
            ("CORE MEMORY", "Waktu itu pas disuruh lu baca au ryul yang 20+ part jujur gua tersiksa banget mar tapi core memory sih"),
        ],
        "debrief": (
        "Maria bunda maria, boleh lah ya gua manggil lu ini. Thats the name we met dan kayaknya bakal terus terpatri di ingatan gua bahwa lu maria. Mar, 2026 banyak gonjang ganjing nya kan? Gua masih inget lu curhat ttg lu bingung hidup mau dibawa kemana. Gua harap sekarang udah aman hidup lu ya, Mar. Baik2 sama pacar lu mar. Gua doain yang terbaik buat kalian. Last, walau kita jarang ngobrol skrg, tapi jangan sungkan klo mau cerita cause gua sebagai teman lu akan selalu dengerin. Good luck, Maria, buat 2027. God will bless you."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Maria.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Mar, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # YAMAEL
    "mael": {
        "nama": "Yamael",
        "codename": "MAEL",
        "alias": ["yamael"],
        "photo": "yamael.jpg",
        "role": "yang suka nyapa di ryullit, terutama yang sering curhat kejadian gak disangka",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Survivor karena idup lu kayak di GTA"),
            ("SIGNATURE LINE", '"Mimi imut deh"'),
            ("CORE MEMORY", "Sehari minimal liat mael di yuyit karena kalau ga rasanya kureng"),
        ],
        "debrief": (
        "Wassup Mael. 2026 berat ga Mael? Kayaknya sih berat ya klo gua inget yang suka lu curhatin di grup alias hidup lu ada aja kejadiannya wkwkwk. Mael, mungkin kalau gua boleh saran, jangan terlalu baik sama orang. Terus kedua, pick yourself first mael. Apalagi ya, 2027 gua harap jadi tahun lu entah apapun yang lu kejar tapi semoga terkabul. May God bless you Mael. Here's three big boom for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke yuyit dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Mael.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Mael, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # MERONA
    "merona": {
        "nama": "Merona",
        "codename": "MERONA",
        "alias": ["teknik", "kalcer", "teknik kalcer"],
        "photo": "merona.jpg",
        "role": "juara 1 kena ragebait kalau udah soal teknik",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Penyabar of the Year (semangat lapraknya)"),
            ("SIGNATURE LINE", '"Gua udah muak banget"'),
            ("CORE MEMORY", "Kalau lu udah dateng terus sambatin laprak, gua langsung menyebut astagfirullah"),
        ],
        "debrief": (
        "Merona anjay gua bingung lu teman apa kating apa kakak, maybe youre all, Mer. First of all, 2027 bakal lebih berat dari 2026 kan? So gua harap tahun ini lu makan dengan bener. Ya betul, stop makan makanan basi karena lu lupa liat atau lupa endus. Gua harap juga lu semakin bahagia sampai lu gaperlu duduk diem lagi di malioboro sampe pagi. Sebagai teman seperjurusan lu (ya beda dikit), gua harap walau tugas lu menyita tapi lu tetap tidur dengan cukup. Vitamin mer janlup. Mungkin terakhir kita big boom for good luck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Merona.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Mer, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # KINDY
    "kinduy": {
        "nama": "kindut",
        "codename": "KINDY",
        "alias": ["kindy", "kindut", "sister hiphop", "sishop"],
        "photo": "kindy.jpg",
        "role": "yang paling update dan mengupdate gua seputar NJZ, mbak nya crush gua si kucing alias haerin",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Minji of the Year"),
            ("SIGNATURE LINE", '"(tiba-tiba ngirim foto atau jj NJZ dalam jumlah banyak setelah ngilang lama)"'),
            ("CORE MEMORY", '"Gua udah kangen banget NJZ, mig. Gua rasa gua gabisa idup tanpa minji"'),
        ],
        "debrief": (
        "Kinduy my sister hiphop side, hows life nduy? Lu jarang banget keliatan gua sampe lupa kadang2. Nduy, 2026 baik ga sama lu? Kalau ga baik, semoga 2027 baik. Oiya jangan lupa kalau lu bisa chat gua buat sambat apapun itu entah dari skandal khh atau idup lu. Theres a reason gua manggil lu sister, okay? Still I hope life treated you better this year cause you deserve it. Semoga NJZ cepet2 balik juga biar lu happy, minji side. Mungkin terakhir kita big boom for good luck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Kin.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Kinduy, and May God be with you always. You'll gonna get to your destination someday, so pls never give up."
    },
    # KIMBERLY
    "kim": {
        "nama": "Kimberly",
        "codename": "KIM SIDE",
        "alias": ["kimberly", "kim side", "kin"],
        "photo": "kimberly.jpg",
        "role": "yang paling semangat minta rekom khh",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best KHH Beginner, karena tiba-tiba skypass merajai spo lu"),
            ("SIGNATURE LINE", '"Bang migel kok lu cocok ts mulu"'),
            ("CORE MEMORY", "Kim klo gajadi kimberly aneh betul, gua rasa gua skrg liat dia as kim."),
        ],
        "debrief": (
        "Kim sideee anjay ini dia kimberly tapi bukan rider, anak bangsa seperrantauan carmen, alias kim satu2 nya dah di rc gua. Kim, 2026 kerasa berat ga? Kalau misalnya iya, gua harap tahun ini go easy on you yo. Di 2027 ini gua harap semua yang lu pengenin tercapai cause lu deserve it. Semoga semua yang tadinya hanya angan2 bisa lu dapatkan. Three big boom for good luck, Kim. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Kim.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Kim Side, and May God be with you always. You'll gonna get to your destination someday, so pls never give up."
    },
    # YUE
    "yue": {
        "nama": "Yue",
        "codename": "YUE",
        "alias": ["ohnul"],
        "photo": "yue.jpg",
        "role": "Ohnul Ohnul Ohnul",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Ohnul of the Year, mungkin selamanya lu lah Ohnul"),
            ("SIGNATURE LINE", '"Migel udah lama banget ga ngobrol (trus ilang lagi mungkin tenaganya abis)"'),
            ("CORE MEMORY", "Wkwkwkw mungkin pas nyobain bot kali ya, gua jujur dulu gatau banget bot itu tuh jadi thx ya yue."),
        ],
        "debrief": (
        "Yue anjay ini dia ohnul fenomenal. Yue sibuk kah apa gimana nih soalnya kita jarang ngobrol skrg, tapi kalau diingat dulu banyak banget kita mengobrol yang mana lu lah salah satu sobat gua yue. Anw, 2026 kayaknya agak berat di lu ya kalau ingat cerita lu dan itu but anw semoga 2027 ini lu diberikan yang mantap pol josjis baik segi pasangan maupun karir. Jangan lupa buat istirahat, yue. Semoga semua yang tadinya hanya bisa di angan2 menjadi bisa lu dapatkan di 2027 ini. Three big boom for good luck, yue. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Nul.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, nul ohnul, and May God be with you always. You'll gonna get to your destination someday, so pls never give up."
    },
    # ONSEN
    "telor": {
        "nama": "Ollsen",
        "codename": "TELOR ONSEN",
        "alias": ["onsen", "telon onsen"],
        "photo": "onsen.jpg",
        "role": "Manusia yang 11 12 kayak tai ngambang di sungai",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Ragebaiter, gua emosi terus sama lu sen"),
            ("SIGNATURE LINE", '"Mig gua mau cerita (terus kaga jadi)"'),
            ("CORE MEMORY", "Gatau dah sen banyak asli wkwkwwk tapi semuanya memancing emosi gua"),
        ],
        "debrief": (
        "Lor telor, jujur dah lu ngocol betol gua kadang pengen nabok lu. Tapi sen, lu salah satu orang yg gua yakin bisa gua temenin di kala susah. Sen, 2027 semoga semua yg lu khawatirin hilang kekhawatirannya. Semoga sidang sidang lu ga bikin lu beruban apalagi botak. Di 2027 ini gua harap semua yang lu pengenin tercapai cause lu deserve it walau lu kayak tai. Semoga semua yang tadinya hanya angan2 bisa lu dapatkan, dan last heres three big boom for good luck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke gua dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Lor Telor.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Lor, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # OZREN
    "oren": {
        "nama": "Ozren",
        "codename": "LADDER",
        "alias": ["ladder", "soun", "induk lui", "ozren"],
        "photo": "ozren.jpg",
        "role": "ladder LNGSOHT",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Ohyul deh biar lu happy"),
            ("SIGNATURE LINE", '"Woy migel yang bener dikit"'),
            ("CORE MEMORY", "Mungkin kalau ente udah ngomel di grup, soalnya gua seneng ngajak ribut"),
        ],
        "debrief": (
        "Ren, belakangan sibuk amat wkwk anw semoga tahun ini lu lebih santai hidupnya. Coba buat tarik nafas yang panjang and just enjoy life the way it is in the present. Shits are gon get heavy af tentunya apalagi makin dewasa tapi jangan selalu fokus ke yg negatif. Klo lu lagi capek banget, look back dan liat sejauh apa lu udh jalan. Paham lah ya maksud gua. Thx udh ada dan jadi bagian lngsoht semoga di tahun ini kita ber4 ga asing. Cheers to us all, cheers to the gang. Happy new year, and three big boom for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke LNGSOHT dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Ren.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Ren, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # RYAN
    "ryan": {
        "nama": "Ryan",
        "codename": "RYAN",
        "alias": ["artis kabupaten"],
        "photo": "ryan.jpg",
        "role": "bontot grup kita ber3 yang suka tiba-tiba galau tiba-tiba semangat",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best SOBAT of the Year"),
            ("SIGNATURE LINE", '"Si Migel mah emang gitu, harus gua mulu yang jadi penerjemah dia sama pliki"'),
            ("CORE MEMORY", "Semua core memory bersama lu ber2 anjay seneng ga lu dah lah gitu."),
        ],
        "debrief": (
        "Yan, sibuk betul ya lu wkwkwk udh lama kita kaga bergosip ria. Anw, udh kelar kan ospek lu skrg? Ciaelah ril kuliahan. Maka dari itu, semangat. Kedepannya bakal lebih sulit gua yakin, hidup bakal lebih serius. But on the other hand, gua yakin lu bisa melewatinya. Kalaupun lu gabisa, chat aja ke grup buat sambat. Jangan sampe asing dah kita di 2027 ini. Semoga semua yang tadinya hanya angan2 bisa lu dapatkan. Terakhir, three big boom for good luck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke pacar lu dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, yan.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, yan, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # ROJER
    "rojer": {
        "nama": "Roger Vox",
        "codename": "ROGER SUMATRA",
        "alias": ["roger", "minsik", "dpn"],
        "photo": "rojer.jpg",
        "role": "sing paling semangat nyuruh orang buat berolahraga",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best SOBAT of the Year"),
            ("SIGNATURE LINE", '"anything yang borderline furry, saru, dan lainnya"'),
            ("CORE MEMORY", "Semua core memory bersama lu ber2 anjay seneng ga lu dah lah gitu."),
        ],
        "debrief": (
        "Jer Rojer, nah ini dia dpn kc side kita. Hidup lagi gonjang ganjing betul ya jer? Yakin sih gua lu pasti lagi capek2nya. Makadari itu gua doain semoga yang buruk2 ga kebawa ke 2026 dan di 2027 ini cuma hal baik yang nempelin lu. Jangan suka dipendem sendiri jer, coba lah lu sambat kayak si ryan tuh tapi mungkin tiap hari niscaya dada lu pasti lebih ringan. Things come and go, but life must go on. Jangan suka nyalahin diri sendiri yo. Ingat dah pokoknya ada grup buat lu sambat, dan di tahun ini kita ber3 jangan sampe asing. Three big boom for good luck, Jer. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke gua dan ryan dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Jer.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Jer, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # EMILY
    "emily": {
        "nama": "Emily",
        "codename": "EMILY SULE",
        "alias": ["sule"],
        "photo": "emily.jpg",
        "role": "manusia yang suka bilang gua doroti padahal dia lupa balas",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Sule of the Year"),
            ("SIGNATURE LINE", '"ah mig lu doroti mulu (abis itu ga bales gua 2 minggu)"'),
            ("CORE MEMORY", "Dulu pas bareng sama umi, thats one of best time yang gua rasain"),
        ],
        "debrief": (
        "Emily sulee ah ini dia sule side gua yang udah lama banget kita kaga ngobrol. Em apakabar dah lu skrg wkwk gua kayaknya jarang banget ngobrol ke lu. Tapi em, semua aman kan? Semoga kalau gaaman cepet aman em. Gua tau lu orangnya suka ngepush but still jangan lupa istirahat yo. Youre gonna need it. Di 2027 ini gua harap semua yang lu pengenin tercapai cause lu deserve it. Semoga semua yang tadinya hanya angan2 bisa lu dapatkan. Three big boom for good luck, em. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Em.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, em, and May God be with you always. You'll gonna get to your destination someday, so pls never give up."
    },
    # LUCY
    "lulu": {
        "nama": "Lucy",
        "codename": "LULU",
        "alias": ["lulu lucy"],
        "photo": "lucy.jpg",
        "role": "Wonhee side one and only yang paling oppa dan paling lucu",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best WONHEE of the Year"),
            ("SIGNATURE LINE", '"Kakak Migu apa kabarnyaaa (terus ngirim stiker lucu)"'),
            ("CORE MEMORY", "Kayaknya pas lu mencoba di oppa oppa kan, itu lucu banget"),
        ],
        "debrief": (
        "Lulu lucy bukan lulu lemon, possibly the sweetest side kick yang gua kenal. Lulu, semua aman kan? Semoga kalau gaaman cepet aman ya lulu, gua doain. Gua tau lu orangnya suka ngepush, apalagi klo ada kerjaan keliatan sibuk bgt, but still jangan lupa istirahat yo. Youre gonna need it. Di 2027 ini gua harap semua yang lu pengenin tercapai cause lu deserve it, dan semoga semua yang tadinya hanya angan2 bisa lu dapatkan. Three big boom for good luck, lulu. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu diberkahi setiap langkahnya, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Live long, Lulu.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Lulu, and May God be with you always. You'll gonna get to your destination someday, so pls never give up."
    },
    # APIS
        "apis": {
            "nama": "Travis",
            "codename": "APIS",
            "alias": ["trapis", "bale"],
            "photo": "apis.jpg",
            "role": "adek yang paling semangat bawelin gua buat ga minum minum",
            "status": "ACTIVE • 2026 SURVIVOR",
            "stats": [
                ("2026 AWARD", "Best ADEK BAWEL of the Year"),
                ("SIGNATURE LINE", '"Bang lu kalo misal lagi stres jangan tiba-tiba minum, mending lu bilang ke gua... (panjang lanjutannya)"'),
                ("CORE MEMORY", "All late-nights talk menurut gua sangat berharga pis, glad to know you here."),
            ],
            "debrief": (
            "Apis anjay ini dia adek gua sing paling hiphap. Pis, lagi sibuk dan berat ya 2026? Apalagi hp lu begitu. Jujur gua kangen pis yhahaha tapi gimana mau buat. Mungkin gini aja buat sekarang, karena lu memang lg susah dihubungi karena keadaan, ingat ya pis doa gua bakal sama lu. Gua doain lu yang terbaik pis, biar sehat dan selalu dilindungi tuhan. Semoga 2027 baik ke adek gua yang ini, karena dia juga udah baik banget ke orang2. Kalau 2027 ga baik, jangan lupa cerita ke gua. Sebagai abang lu, gua akan ada disini untuk lu. Three big boom for good luck, pis. BOOM BOOM BOOM."
            ),
            "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke dunia dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, apis.",
            "toast_msg": "Jos? JIS. Good Luck di 2027, pis, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
        },
    # HILMY
    "hilmuy": {
        "nama": "hilmuy",
        "codename": "HILMY",
        "alias": ["hilmy"],
        "photo": "hilmy.jpg",
        "role": "sing paling depan klo soal mabora",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best SEONGHYEON of the Year"),
            ("SIGNATURE LINE", '"Bang lu udah ga anggap gua adek ya? udah ga sayang gua ya?"'),
            ("CORE MEMORY", "Hilmy klo udah manyun manyun dah masuk dah tuh ke core memory."),
        ],
        "debrief": (
        "Hilmuyy ah ini dia side kick gua yang udah lama banget kita kaga ngobrol. Muy, apakabar dah lu skrg wkwk gua kayaknya jarang banget ngobrol ke lu. Tapi muy, semua aman kan? Semoga kalau gaaman cepet aman muy. Gua tau lu orangnya suka ngepush but still jangan lupa istirahat yo. Youre gonna need it. Jangan keseringan mabok juga. Di 2027 ini gua harap semua yang lu pengenin tercapai cause lu deserve it. Semoga semua yang tadinya hanya angan2 bisa lu dapatkan. Three big boom for good luck, muy. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke gua dan ryan dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Jer.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Jer, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # JEJA
    "jejuy": {
        "nama": "Jeja",
        "codename": "JEJA AMANDA",
        "alias": ["jejuy", "jeja amanda", "amanda"],
        "photo": "jeja.jpg",
        "role": "Manusia paling antusias soal F1 dan Haerin (bro lurus cuma buat Haerin)",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Yapper of the Year, kalau udah yap bisa banyak banget yang dia omongin"),
            ("SIGNATURE LINE", '"SYALALALALA (niatnya buruk karena ngejek gua)"'),
            ("CORE MEMORY", "Banyak tapi yang paling gua inget kalau jeja udh ngebuatin gua gambar, mulai dari yang burger dan kodok walaupun gua ga ngerti ngapa kodok"),
        ],
        "debrief": (
        "Jeja amanda yang kerap gua sapa jejuy ini top 1 orang ngebalesnya jam 1 malem terus cekikikan sendiri kayaknya emg udh kena saraf lu ja. Tapi dibalik itu, banyak banget momen yang udh gua lewati bersama si jeja di 2026 mulai dari grup itu, kemudian dorm itu yang dramanya lucu mampus, all the late night talks, etc. Intinya si jeja jeja ini sobat gua banget dah. Ja, 2026 gonjang ganjing ya? Jangan lupa ada gua yg siap dengerij lu klo butuh. Gua harap lu kaga pernah gaenakan sama gua, keep being lu yg asu itu ja. 2027 ini semoga kerjaan lu makin santai dengan uang yang makin banyak, pun kalau mau lanjut kuliah semoga diterima di tempat yang lu pengenin selama ini. Things gon get harsh af ja, namanya jg pendewasaan, tapi gua berharap dan berdoa lu kuat melewatinya. Three big boom for good luck, ja. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke gua dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Ja.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Ja, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # NOYEL
    "noyel": {
        "nama": "NOYA",
        "codename": "NOYA/ARKAEL",
        "alias": ["Noya", "el", "yel", "arkael"],
        "photo": "noyel.jpg",
        "role": "Partner ngobrol ngolor ngidul jam 2 pagi di sepanjang 2026",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best Partner Bengong Bengong, soalnya ada kayaknya kita chatan cuma ngobrol nanya lagi bengong pakaga"),
            ("SIGNATURE LINE", '"Mig nirmana gua ini nirmana gua itu"'),
            ("CORE MEMORY", "Kalau sekarang sih gua inget lu sebagai manusia nirmana yel."),
        ],
        "debrief": (
        "Noya noyel el apa ya el nya el? Wkwkwk udah lah ya lu selamanya noyel di otak gua. Nirmana gua mana el? Preng. Gua terharu dikit dah yel, dulu kayaknya nemenin lu dari jaman bengang bengong jam 2 malem saking gaada kerjaan nya kita sampe skrg lu udh sibuk terus walaupun gua yakin lu muak juga liat tugas. Tapi yel, liat dah? Lu udh sejauh ini jalannya yel. Nyang artinye apa? Artinye lu bisa jalan lebih jauh lagi yel. Nirmana nirmana brengsek itu gaakan ngestop lu yel. Gua yakin lu bisa. 2027 ini makin keren ya yel? Gua 100% yakin lu akan makin bersinar dan gua siap jadi salah satu temen yang nyaksiin lu sukses. Three big boom for good luck, ja. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke gua dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Yel.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Yels, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # ISHAERA
    "sha": {
        "nama": "Ishaera",
        "codename": "OWYWYS",
        "alias": ["owy", "snowy", "snowynter", "owysys", "owy"],
        "photo": "ishaera.jpg",
        "role": "Manusia yang selalu kemusuhan sama gua gatau kenapa",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best ENEMYFRIEND of the Year, karena seneng banget ngeblok gua ngebuli gua"),
            ("SIGNATURE LINE", '"Kayaknya aku ketularan kamu stres deh duw (padahal emang dia stres sendiri tapi harus tuh nyalahin gua)"'),
            ("CORE MEMORY", "Kalau lu udah gosip hahaha anjir all hell brakes loose."),
        ],
        "debrief": (
        "Owywys anjay lama banget dah temenan kita ini. Wy, belakangan sibuk amat wkwk jadi kaga ngobrol ngolor ngidul kayak dulu. Anw semoga tahun ini lu lebih santai hidupnya. Coba buat tarik nafas yang panjang and just enjoy life the way it is in the present. Shits are gon get heavy af tentunya apalagi makin dewasa tapi jangan selalu fokus ke yg negatif. Klo lu lagi capek banget, look back dan liat sejauh apa lu udh jalan. Paham lah ya maksud gua. Thx udh ada dan semoga mimpi mimpi lu yang gede mulia dan tinggi itu tercapai. Gua beneran rooting for you wy. Cheers to you dan pacar lu (jaya jaya) dan happy new year, and three big boom for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke gua dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Sha.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Sha, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # SHUBEY
    "subet": {
        "nama": "Shubey",
        "codename": "SHUBET ADMIN MANIP",
        "alias": ["shubey", "shubet", "subey", "admin manips", "admin manip", "partner manip", "partner manips"],
        "photo": "shubey.jpg",
        "role": "Sing paling alus wangi tangannya kalau soal ngedit mengedit (curiga ini orang betulan admin manips)",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best GURU MANIPS dan PARTNER MANIPS of the Year"),
            ("SIGNATURE LINE", '"Bang gua udah lama ga mengasah skill gua, sebut siapa dan siapa buat manips cepetan"'),
            ("CORE MEMORY", "WKWKWKWK Manips lu yang aldi taher itu paling gacor sampe sekarang bet kaga bisa digantiin."),
        ],
        "debrief": (
        "Subetttt guru manips gua njir ini, beneran gua selamanya berterima kasih sama lu bet. Kapan kapan kita sparring lagi ya bet? Anw gua seneng dah reconnect sama lu bet walau lu belakangan sibuk amat (sampe lrp) wkwk anw semoga tahun ini lu lebih santai hidupnya. Bet, coba buat tarik nafas yang panjang and just enjoy life the way it is in the present. Shits are gon get heavy af tentunya apalagi makin dewasa tapi jangan selalu fokus ke yg negatif. Klo lu lagi capek banget, look back dan liat sejauh apa lu udh jalan. Paham lah ya maksud gua. Thx udh jadi subet, banyak ketawa gua thx to lu bet. Cheers to us both, cheers to the life we led. Happy new year, and three big boom for goodluck. BOOM BOOM BOOM."
        ),
        "objective": "Semoga lu selalu sehat walafiat, selalu sabar ke gua dan ke semua orang, dan semoga diberikan rejeki yang lebih dari yang lu inginkan. Cheers and peaceout, Bet.",
        "toast_msg": "Jos? JIS. Good Luck di 2027, Bet, and May God be with you always. You'll gonna get to your destination someday, so pls never give up.",
    },
    # BABYPING
    "babyping": {
        "nama": "Alaia Romanovna",
        "codename": "WIFEY, Teman Hidup",
        "alias": ["sayang", "ayya", "alaia", "baby", "wife", "istri", "pacar", "carmen"],
        "photo": "ayya.jpg",
        "role": "PACARKU SAYANGKU CINTAKU SEGALA-GALAKU, AYYAKU",
        "status": "ACTIVE • 2026 SURVIVOR",
        "stats": [
            ("2026 AWARD", "Best GIRLFRIEND of the Year, best person I can ever wished for"),
            ("SIGNATURE LINE", '"Sayangggg ciuman yuk?"'),
            ("CORE MEMORY", "Semua hal yang sama kamu rasanya berharga, boleh di cek kayaknya aku hafal semua (serius aku ga gombal, bener ini)"),
        ],
        "debrief": (
        "Selamat tahun baru sayangku cintaku ayyaku istriku tersayang. Cieeee udah ganti tahun ditemani aku. Sayang, aku mungkin salah satu saksi yang bisa bilang 2026 kamu berat banget, dan karena itu aku mau bilang lagi disini "
        "kalau aku sangat sangat SANGAT bangga sama kamu. Pacarku yang cantik ini mungkin wanita terkuat yang ada. Baby, terima kasih ya udah mau kenalan sama aku, suka sama aku, pacaran sama aku, jatuh cinta sama aku. Sungguhan "
        "kamu tuh berharga banget buat aku. Kalau ditanya secinta apa mungkin butuh banyak banget waktu buat ngejabarinnya. Ayya sayang, loving you has been my greatest pleasure di 2026, jadi aku ijin buat minta lagi waktunya di 2027 ini ya? "
        "Kemudian, aku doakan semua yang terbaik buat pacarku. Bener-bener semua yang terbaik karena kamu orang paling deserved to be happy. Hopefully, aku juga bisa jadi salah satu alasan kamu senyum dan bahagia. Sayang, lama-lama sama "
        "aku ya? I cant be without you, sayang. I think I love you a little bit too much. Hopefully you wont mind hehe. Intinya I love youuuu sayang. I LOVE YOU I LOVE YOU."
        ),
        "objective": "2027 gas kita olahraga, menuju miguayya sehat? aku bakal dukung kamu sih mau gimana aja. Terus mam banyak-banyak yaaa, aku suka kamu mam banyak. Mbul, misi paling penting ini... bahagia ya? I'll try to make you happy mbul, but I hope kamu bisa bahagia sendiri juga. Oke? Oke? Cium aku nanti kalau oke ya.",
        "toast_msg": "Proud of you the most, istriku. No one and nothing prettier and lovelier than you. I love you the most cayanggg ❤️",
    },
}

def find_user(raw_input):
    cleaned = raw_input.strip().lower()
    if not cleaned:
        return None
    for key, data in FRIENDS.items():
        aliases = [a.strip().lower() for a in data.get("alias", [])]
        if cleaned == key or cleaned in aliases:
            return key
    return None

def play_hud_fireworks():
    # (posisi kiri %, atas %, delay detik, warna 1, warna 2, jumlah percikan, jangkauan px)
    bursts = [
        (50, 44, 0.00, "#38BDF8", "#E0F2FE", 20, 125),  # Tengah: Arc Reactor cyan
        (24, 28, 0.30, "#FBBF24", "#FEF3C7", 14, 95),   # Kiri atas: emas New Year
        (76, 25, 0.55, "#34D399", "#7DD3FC", 14, 95),   # Kanan atas: emerald-cyan
    ]

    items_html = []
    for cx, cy, base_delay, c1, c2, count, max_dist in bursts:
        items_html.append(
            f'<span class="hud-ring" style="left:{cx}%;top:{cy}%;border-color:{c1};'
            f'animation-delay:{base_delay:.2f}s;"></span>'
        )
        for i in range(count):
            deg = (360 / count) * i + random.uniform(-6, 6)
            rad = math.radians(deg)
            dist = random.uniform(max_dist * 0.55, max_dist * 1.15)
            dx = math.cos(rad) * dist
            dy = math.sin(rad) * dist
            rot = deg + 90
            color = c1 if i % 2 == 0 else c2
            delay = base_delay + random.uniform(0.0, 0.08)
            dur = random.uniform(0.95, 1.35)
            items_html.append(
                f'<span class="hud-spark" style="left:{cx}%;top:{cy}%;background:{color};'
                f'--dx:{dx:.1f}px;--dy:{dy:.1f}px;--rot:{rot:.1f}deg;'
                f'animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s;"></span>'
            )

    css = (
        "<style>"
        ".hud-fx-layer{position:fixed;inset:0;width:100vw;height:100vh;z-index:9999;"
        "pointer-events:none;overflow:hidden;contain:strict;}"
        ".hud-ring{position:absolute;width:120px;height:120px;border-radius:50%;"
        "border:3px solid #38BDF8;box-shadow:0 0 12px rgba(56,189,248,0.45);"
        "transform:translate(-50%,-50%) scale(0.15);opacity:0;"
        "will-change:transform,opacity;animation:hudRing 0.9s cubic-bezier(0.16,1,0.3,1) forwards;}"
        ".hud-spark{position:absolute;width:3.5px;height:16px;border-radius:99px;opacity:0;"
        "will-change:transform,opacity;animation:hudSpark 1.15s cubic-bezier(0.12,0.8,0.2,1) forwards;}"
        ".hud-fx-banner{position:fixed;top:42%;left:50%;transform:translate(-50%,-50%) scale(0.92);"
        "background:rgba(4,7,15,0.9);border:1px solid #38BDF8;color:#E0F2FE;"
        "font-family:'JetBrains Mono',monospace;font-size:0.72rem;font-weight:600;"
        "letter-spacing:0.13em;text-transform:uppercase;padding:0.55rem 0.95rem;"
        "border-radius:8px;white-space:nowrap;opacity:0;"
        "animation:hudBanner 1.75s ease forwards;}"
        "@keyframes hudRing{"
        "0%{transform:translate(-50%,-50%) scale(0.15);opacity:0.95;}"
        "100%{transform:translate(-50%,-50%) scale(2.8);opacity:0;}}"
        "@keyframes hudSpark{"
        "0%{transform:translate(-50%,-50%) translate3d(0,0,0) rotate(var(--rot)) scaleY(0.45);opacity:1;}"
        "62%{transform:translate(-50%,-50%) translate3d(var(--dx),var(--dy),0) rotate(var(--rot)) scaleY(1);opacity:1;}"
        "100%{transform:translate(-50%,-50%) translate3d(var(--dx),calc(var(--dy) + 42px),0) rotate(var(--rot)) scaleY(0.3);opacity:0;}}"
        "@keyframes hudBanner{"
        "0%{opacity:0;transform:translate(-50%,-50%) scale(0.9);}"
        "16%{opacity:1;transform:translate(-50%,-50%) scale(1);}"
        "72%{opacity:1;transform:translate(-50%,-50%) scale(1);}"
        "100%{opacity:0;transform:translate(-50%,-50%) scale(1.04);}}"
        "</style>"
    )
    banner = '<div class="hud-fx-banner">⚡ PROTOCOL 2027 ACTIVATED</div>'
    st.markdown(f'{css}<div class="hud-fx-layer">{"".join(items_html)}{banner}</div>', unsafe_allow_html=True)



# ==========================================
# CSS KHUSUS HP (AVENGERS / STARK TERMINAL)
# ==========================================
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Rajdhani:wght@600;700&display=swap');

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stHeader"] {
        background:
            radial-gradient(circle at 50% 0%, rgba(14, 165, 233, 0.18) 0%, transparent 55%),
            linear-gradient(180deg, #04070F 0%, #070D1B 60%, #03050A 100%) !important;
        color: #E2E8F0 !important;
        font-family: 'JetBrains Mono', monospace;
    }

    /* Pola grid tipis ala HUD (ringan, murni CSS) */
    .hud-grid {
        position: fixed;
        inset: 0;
        z-index: 0;
        pointer-events: none;
        background-image:
            linear-gradient(rgba(56, 189, 248, 0.04) 1px, transparent 1px),
            linear-gradient(90deg, rgba(56, 189, 248, 0.04) 1px, transparent 1px);
        background-size: 28px 28px;
        contain: strict;
    }

    #MainMenu, footer, header, [data-testid="stToolbar"] {
        visibility: hidden !important;
        height: 0 !important;
    }

    /* Ukuran layar HP */
    .block-container {
        position: relative;
        z-index: 1;
        width: 100% !important;
        max-width: 430px !important;
        padding: 2.4rem 1.2rem 3rem 1.2rem !important;
        margin: 0 auto !important;
    }

    /* Panel header HUD */
    .hud-card {
        position: relative;
        background: rgba(10, 18, 36, 0.82);
        border: 1px solid rgba(56, 189, 248, 0.35);
        border-radius: 14px;
        padding: 1.8rem 1.35rem 1.5rem 1.35rem;
        text-align: center;
        box-shadow: 0 0 28px rgba(14, 165, 233, 0.12), inset 0 0 18px rgba(14, 165, 233, 0.05);
        margin-bottom: 0.4rem;
    }
    /* Aksen siku pojok kiri-atas & kanan-bawah */
    .hud-card::before,
    .hud-card::after {
        content: "";
        position: absolute;
        width: 16px;
        height: 16px;
        border-color: #38BDF8;
        border-style: solid;
        pointer-events: none;
    }
    .hud-card::before {
        top: -1px;
        left: -1px;
        border-width: 2.5px 0 0 2.5px;
        border-radius: 14px 0 0 0;
    }
    .hud-card::after {
        bottom: -1px;
        right: -1px;
        border-width: 0 2.5px 2.5px 0;
        border-radius: 0 0 14px 0;
    }

    /* Ikon Arc Reactor SVG */
    .arc-wrap {
        width: 74px;
        height: 74px;
        margin: 0 auto 1rem auto;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .arc-spin {
        animation: arcRotate 14s linear infinite;
        transform-origin: center;
        will-change: transform;
    }
    @keyframes arcRotate {
        from { transform: rotate(0deg); }
        to   { transform: rotate(360deg); }
    }

    .hud-badge {
        display: inline-block;
        font-size: 0.68rem;
        font-weight: 600;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: #7DD3FC !important;
        background: rgba(14, 165, 233, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.35);
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        margin-bottom: 0.75rem;
    }
    .hud-badge.granted {
        color: #6EE7B7 !important;
        background: rgba(16, 185, 129, 0.12);
        border-color: rgba(52, 211, 153, 0.45);
    }

    .hud-title {
        font-family: 'Rajdhani', sans-serif;
        font-size: 2.25rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #F8FAFC !important;
        line-height: 1.08;
        margin: 0 0 0.45rem 0;
        text-shadow: 0 0 18px rgba(56, 189, 248, 0.35);
    }
    .hud-sub {
        font-size: 0.78rem;
        color: #94A3B8 !important;
        letter-spacing: 0.04em;
        line-height: 1.55;
        margin: 0;
    }
    .hud-meta {
        margin-top: 1.1rem;
        padding-top: 0.85rem;
        border-top: 1px dashed rgba(56, 189, 248, 0.25);
        display: flex;
        justify-content: space-between;
        font-size: 0.68rem;
        color: #64748B;
        letter-spacing: 0.08em;
    }
    .hud-dot {
        color: #38BDF8;
    }

    /* Panel form terminal */
    [data-testid="stForm"] {
        background: rgba(10, 18, 36, 0.82) !important;
        border: 1px solid rgba(56, 189, 248, 0.3) !important;
        border-radius: 14px !important;
        padding: 1.25rem 1.2rem 1.2rem 1.2rem !important;
        box-shadow: 0 0 24px rgba(14, 165, 233, 0.08) !important;
    }

    [data-testid="stTextInput"] label p {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.74rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.12em !important;
        text-transform: uppercase !important;
        color: #7DD3FC !important;
        margin-bottom: 0.35rem !important;
    }

    /* Paksa semua wrapper kotak input jadi gelap & hilangkan border merah */
    [data-testid="stTextInput"] [data-testid="stTextInputRootElement"],
    [data-testid="stTextInput"] div[data-baseweb="input"] {
        background-color: #050A15 !important;
        border: 1px solid rgba(56, 189, 248, 0.45) !important;
        border-radius: 8px !important;
        box-shadow: none !important;
    }
    [data-testid="stTextInput"] [data-testid="stTextInputRootElement"]:focus-within,
    [data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
        border-color: #38BDF8 !important;
        box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.22) !important;
    }
    [data-testid="stTextInput"] div[data-baseweb="base-input"],
    [data-testid="stTextInput"] div:has(> input),
    [data-testid="stTextInput"] div:has(> div > input) {
        background-color: #050A15 !important;
        border: none !important;
        box-shadow: none !important;
    }
    [data-testid="stTextInput"] input {
        font-family: 'JetBrains Mono', monospace !important;
        background-color: #050A15 !important;
        color: #F0F9FF !important;
        -webkit-text-fill-color: #F0F9FF !important;
        caret-color: #38BDF8 !important;
        border: none !important;
        font-size: 0.92rem !important;
        letter-spacing: 0.08em !important;
        padding: 0.7rem 0.85rem !important;
        color-scheme: dark !important;
    }
    [data-testid="stTextInput"] input::placeholder {
        color: #64748B !important;
        -webkit-text-fill-color: #64748B !important;
        letter-spacing: 0.03em !important;
    }
    /* Cegah autofill Chrome/Edge bikin kotak balik putih */
    [data-testid="stTextInput"] input:-webkit-autofill,
    [data-testid="stTextInput"] input:-webkit-autofill:hover,
    [data-testid="stTextInput"] input:-webkit-autofill:focus {
        -webkit-text-fill-color: #F0F9FF !important;
        -webkit-box-shadow: 0 0 0 1000px #050A15 inset !important;
        caret-color: #38BDF8 !important;
    }
    /* Hilangkan ikon mata dobel bawaan Edge/Windows */
    [data-testid="stTextInput"] input::-ms-reveal,
    [data-testid="stTextInput"] input::-ms-clear {
        display: none !important;
    }
    [data-testid="stTextInput"] div:has(> button),
    [data-testid="stTextInput"] button,
    [data-testid="stTextInput"] button:hover {
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    [data-testid="stTextInput"] button svg {
        fill: #7DD3FC !important;
        color: #7DD3FC !important;
    }
    [data-testid="InputInstructions"] {
        display: none !important;
    }

    /* Tombol authenticate / logout */
    div.stFormSubmitButton > button,
    div.stButton > button {
        width: 100% !important;
        background: linear-gradient(90deg, #0284C7 0%, #38BDF8 100%) !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.68rem 1rem !important;
        margin-top: 0.35rem !important;
        box-shadow: 0 0 18px rgba(56, 189, 248, 0.3) !important;
        transition: opacity 0.15s ease;
    }
    div.stFormSubmitButton > button p,
    div.stButton > button p {
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 1.08rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.14em !important;
        text-transform: uppercase !important;
        color: #030712 !important;
        margin: 0 !important;
    }
    div.stFormSubmitButton > button:hover,
    div.stButton > button:hover {
        opacity: 0.9;
    }

    /* Versi tombol sekunder untuk Switch User */
    .btn-ghost div.stButton > button {
        background: transparent !important;
        border: 1px solid rgba(56, 189, 248, 0.4) !important;
        box-shadow: none !important;
    }
    .btn-ghost div.stButton > button p {
        color: #7DD3FC !important;
    }

    [data-testid="stAlert"] {
        border-radius: 8px !important;
        margin-top: 0.75rem !important;
        font-size: 0.8rem !important;
    }

    /* Home screen greeting */
    .welcome-name {
        font-family: 'Rajdhani', sans-serif;
        font-size: 2.15rem;
        font-weight: 700;
        color: #F8FAFC !important;
        line-height: 1.15;
        margin: 0.2rem 0 0.6rem 0;
        text-shadow: 0 0 18px rgba(52, 211, 153, 0.3);
    }
    .welcome-accent {
        color: #38BDF8;
    }
        /* Styling foto profil di home screen */
    [data-testid="stImage"] {
        width: 100% !important;
        margin: 0.7rem 0 0.35rem 0 !important;
    }
    [data-testid="stImage"] img {
        width: 100% !important;
        aspect-ratio: 4 / 3;
        object-fit: cover;
        object-position: center 20%;
        border-radius: 12px !important;
        border: 1px solid rgba(56, 189, 248, 0.45);
        box-shadow: 0 0 22px rgba(14, 165, 233, 0.16);
        display: block;
    }
    .photo-placeholder {
        width: 100%;
        aspect-ratio: 4 / 3;
        border-radius: 12px;
        border: 1px dashed rgba(56, 189, 248, 0.4);
        background: rgba(5, 10, 21, 0.85);
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: #64748B;
        font-size: 0.76rem;
        padding: 1rem;
        margin: 0.7rem 0 0.35rem 0;
    }

    /* Strip role & status di bawah foto */
    .dossier-strip {
        display: flex;
        justify-content: space-between;
        gap: 8px;
        background: rgba(10, 18, 36, 0.82);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 10px;
        padding: 0.65rem 0.85rem;
        margin-bottom: 0.85rem;
        font-size: 0.68rem;
        letter-spacing: 0.06em;
    }
    .strip-label {
        color: #64748B;
        text-transform: uppercase;
        display: block;
        margin-bottom: 2px;
    }
    .strip-val {
        color: #E0F2FE;
        font-weight: 600;
    }

    /* Kartu konten scroll */
    .dossier-card {
        background: rgba(10, 18, 36, 0.82);
        border: 1px solid rgba(56, 189, 248, 0.28);
        border-radius: 14px;
        padding: 1.15rem 1.15rem 1.1rem 1.15rem;
        margin-bottom: 0.85rem;
        text-align: left;
    }
    .section-tag {
        font-size: 0.68rem;
        font-weight: 600;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: #38BDF8;
        margin-bottom: 0.75rem;
    }
    .stat-row {
        background: rgba(5, 10, 21, 0.75);
        border-left: 3px solid #38BDF8;
        border-radius: 0 8px 8px 0;
        padding: 0.6rem 0.8rem;
        margin-bottom: 0.55rem;
    }
    .stat-row:last-child {
        margin-bottom: 0;
    }
    .stat-label {
        font-size: 0.64rem;
        color: #7DD3FC;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 2px;
    }
    .stat-val {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        font-size: 0.9rem;
        color: #F8FAFC;
        line-height: 1.45;
    }
    .debrief-text {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        font-size: 0.92rem;
        color: #E2E8F0;
        line-height: 1.72;
        margin: 0;
    }
    .debrief-sign {
        margin-top: 0.85rem;
        font-size: 0.76rem;
        color: #7DD3FC;
        font-weight: 600;
        text-align: right;
    }
    .mission-done {
        background: rgba(16, 185, 129, 0.14);
        border: 1px solid rgba(52, 211, 153, 0.45);
        color: #6EE7B7;
        border-radius: 8px;
        padding: 0.7rem 0.9rem;
        text-align: center;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        margin: 0.35rem 0 0.5rem 0;
    }
    /* Tombol Switch Agent versi outline */
    .st-key-btn_switch button {
        background: transparent !important;
        border: 1px solid rgba(56, 189, 248, 0.4) !important;
        box-shadow: none !important;
    }
    .st-key-btn_switch button p {
        color: #7DD3FC !important;
    }

</style>
<div class="hud-grid"></div>
""",
    unsafe_allow_html=True,
)

if "current_user" not in st.session_state:
    st.session_state.current_user = None

# ==========================================
# 1) HALAMAN LOCKSCREEN (AVENGERS TERMINAL)
# ==========================================
if st.session_state.current_user is None:
    st.markdown(
        """
        <div class="hud-card">
            <div class="arc-wrap">
                <svg viewBox="0 0 100 100" width="74" height="74" xmlns="http://www.w3.org/2000/svg">
                    <g class="arc-spin">
                        <circle cx="50" cy="50" r="44" fill="none" stroke="#38BDF8" stroke-width="2" stroke-dasharray="14 8" opacity="0.75"/>
                        <circle cx="50" cy="50" r="35" fill="none" stroke="#7DD3FC" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.6"/>
                    </g>
                    <circle cx="50" cy="50" r="26" fill="rgba(14,165,233,0.12)" stroke="#38BDF8" stroke-width="2.5"/>
                    <polygon points="50,32 65.6,41 65.6,59 50,68 34.4,59 34.4,41" fill="none" stroke="#E0F2FE" stroke-width="2.2" stroke-linejoin="round"/>
                    <circle cx="50" cy="50" r="6" fill="#E0F2FE"/>
                </svg>
            </div>
            <div class="hud-badge">● NEW YEAR INITIATIVE 2027 // LOCKED</div>
            <div class="hud-title">¡Hola, Feliz año!</div>
            <div class="hud-sub">Restricted terminal. Verify your identity to unlock your 2027 Miguel's briefing.</div>
            <div class="hud-meta">
                <span>SYS: <b class="hud-dot">ONLINE</b></span>
                <span>ENC: <b class="hud-dot">MGL-117</b></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("ny_login_form", border=False):
        pwd = st.text_input(
            "Enter Codename / Nickname",
            type="password",
            placeholder="Type your nickname...",
        )
        submitted = st.form_submit_button("Authenticate →")

        if submitted:
            user_key = find_user(pwd)
            if user_key:
                st.session_state.current_user = user_key
                st.rerun()
            else:
                st.error("ACCESS DENIED — C'mon dude, do better.")

# ==========================================
# 2) HOME SCREEN SETELAH LOGIN (SCROLL DOSSIER)
# ==========================================
else:
    user_key = st.session_state.current_user
    user = FRIENDS[user_key]
    safe_nama = html.escape(user["nama"])
    safe_code = html.escape(user.get("codename", "AGENT"))
    safe_role = html.escape(user.get("role", "Squad Member"))
    safe_status = html.escape(user.get("status", "ACTIVE"))
    safe_debrief = html.escape(user.get("debrief", "")).replace("\n", "<br>")
    safe_obj = html.escape(user.get("objective", ""))
    safe_toast = html.escape(user.get("toast_msg", "Happy New Year 2027!"))

    # --- 1) WELCOME CARD ---
    st.markdown(
        f'<div class="hud-card">'
        f'<div class="hud-badge granted">● ACCESS GRANTED // {safe_code}</div>'
        f'<div class="welcome-name">Welcome,  <span class="welcome-accent">{safe_nama}.</div>'
        f'<div class="hud-sub">Identity verified. Ini ringkasan & catatan akhir tahun khusus buat lo.</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # --- 2) FOTO PROFIL (langsung pakai st.image, tanpa Base64) ---
    photo_name = user.get("photo", "")
    photo_path = os.path.join(BASE_DIR, photo_name) if photo_name else ""
    if photo_path and os.path.exists(photo_path):
        st.image(photo_path)
    else:
        safe_photo = html.escape(photo_name or "foto.jpg")
        st.markdown(
            f'<div class="photo-placeholder">Taruh file <b>{safe_photo}</b> di folder yang sama dengan new_year.py</div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        f'<div class="dossier-strip">'
        f'<div><span class="strip-label">Role</span><span class="strip-val">{safe_role}</span></div>'
        f'<div style="text-align:right;"><span class="strip-label">Status</span><span class="strip-val" style="color:#34D399;">{safe_status}</span></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # --- 3) 2026 QUICK STATS / AWARD ---
    stats_html = "".join(
        f'<div class="stat-row">'
        f'<div class="stat-label">{html.escape(label)}</div>'
        f'<div class="stat-val">{html.escape(val)}</div>'
        f'</div>'
        for label, val in user.get("stats", [])
    )
    if stats_html:
        st.markdown(
            f'<div class="dossier-card">'
            f'<div class="section-tag">// 2026 AGENT STATS</div>'
            f'{stats_html}'
            f'</div>',
            unsafe_allow_html=True,
        )

    # --- 4) PARAGRAF UCAPAN (MISSION DEBRIEF) ---
    st.markdown(
        f'<div class="dossier-card">'
        f'<div class="section-tag">// MISSION DEBRIEF</div>'
        f'<p class="debrief-text">{safe_debrief}</p>'
        f'<div class="debrief-sign">— Miguel Corberò </div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # --- 5) HARAPAN 2027 ---
    st.markdown(
        f'<div class="dossier-card">'
        f'<div class="section-tag">// 2027 MISSION OBJECTIVE</div>'
        f'<p class="debrief-text">{safe_obj}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # --- 6) TOMBOL INTERAKTIF ACCEPT MISSION ---
    mission_key = f"accepted_{user_key}"
    fx_key = f"fx_{user_key}"

    def accept_mission():
        st.session_state[mission_key] = True
        st.session_state[fx_key] = True

    if st.session_state.get(mission_key, False):
        if st.session_state.get(fx_key, False):
            st.session_state[fx_key] = False
            play_hud_fireworks()
        st.markdown(
            f'<div class="mission-done">✓ MISSION ACCEPTED — {safe_toast}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.button(
            "Accept 2027 Mission →",
            key="btn_accept",
            on_click=accept_mission,
            use_container_width=True,
        )

    # --- 7) GANTI AKUN ---
    if st.button("← Switch Agent", key="btn_switch"):
        st.session_state.current_user = None
        st.rerun()
