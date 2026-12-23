"""Käännökset: englanti -> (fi, ja, zh, ko, ar).

Avain on sivun tekstisolmu tai attribuutti täsmälleen sellaisena kuin se on englanninkielisellä sivulla.
"tagi|teksti" ohittaa pelkän tekstin, jos sama sana tarvitsee eri käännöksen eri paikassa.
None = jätetään ennalleen kaikilla kielillä.
"""
ORDER = ('fi', 'ja', 'zh', 'ko', 'ar')

KEEP = {'Lapland Whispers', 'Lapland', 'Whispers', 'Kilpisjärvi', 'Inari', 'Live', 'Instagram', 'EN',
        'bookings@laplandwhispers.com', '2', '3', '4', '5', '6', '14:58', '14:59'}

T = {
    # ------------------------------------------------------------ titles and descriptions
    'Lapland Whispers – Private log villa in Kilpisjärvi, Finnish Lapland': (
        'Lapland Whispers – Yksityinen hirsihuvila Kilpisjärvellä',
        'Lapland Whispers – キルピスヤルヴィの一棟貸しログヴィラ｜フィンランド・ラップランド',
        'Lapland Whispers – 芬兰拉普兰基尔皮斯耶尔维（Kilpisjärvi）私人原木别墅',
        'Lapland Whispers – 핀란드 라플란드 킬피스얘르비의 프라이빗 통나무 빌라',
        'Lapland Whispers – فيلا خشبية خاصة في كيلبيسيارفي، لابلاند الفنلندية'),
    'A private log villa for six under Saana fell in Kilpisjärvi, two to two and a half hours from Tromsø, and an off-grid A-frame by a lake in Inari. No resort, no queues, no tour buses.': (
        'Yksityinen hirsihuvila kuudelle Saanan juurella Kilpisjärvellä, kahden tai kahden ja puolen tunnin ajomatkan päässä Tromssasta, ja sähköverkon ulkopuolinen A-talo järven rannalla Inarissa. Ei hotellialuetta, ei jonoja, ei turistibusseja.',
        'キルピスヤルヴィ、サーナ山の麓に建つ6名様までの一棟貸しログヴィラ。トロムソから車で2時間から2時間半。イナリの湖畔には、オフグリッドのAフレームも。リゾートも、行列も、観光バスもありません。',
        '基尔皮斯耶尔维萨纳山脚下的私人原木别墅，可住六人，距特罗姆瑟两到两个半小时车程；另有一座位于伊纳里湖畔的离网A字形木屋。没有度假村，没有排队，没有旅游大巴。',
        '킬피스얘르비 사나산 아래 자리한 6인용 프라이빗 통나무 빌라. 트롬쇠에서 차로 2시간에서 2시간 반. 이나리 호숫가에는 오프그리드 A프레임이 있습니다. 리조트도, 줄도, 관광버스도 없습니다.',
        'فيلا خشبية خاصة لستة أشخاص عند سفح جبل سانا في كيلبيسيارفي، على بُعد ساعتين إلى ساعتين ونصف من ترومسو، وكوخ على شكل حرف A خارج شبكة الكهرباء على ضفة بحيرة في إيناري. لا منتجعات، لا طوابير، لا حافلات سياحية.'),
    'Inari – an off-grid A-frame for projects | Lapland Whispers': (
        'Inari – A-talo erämaassa projekteille | Lapland Whispers',
        'イナリ – プロジェクトのためのオフグリッドAフレーム | Lapland Whispers',
        '伊纳里 – 为创作项目开放的离网A字形木屋 | Lapland Whispers',
        '이나리 – 프로젝트를 위한 오프그리드 A프레임 | Lapland Whispers',
        'إيناري – كوخ خارج الشبكة للمشاريع | Lapland Whispers'),
    'An off-grid A-frame cabin alone in old forest by a lake in Inari, Finnish Lapland. Wood stove, solar power, sauna cabin on the shore. Hosted for two or three projects a year.': (
        'Sähköverkon ulkopuolinen A-talo yksin vanhassa metsässä järven rannalla Inarissa. Puuhella, aurinkosähkö ja saunamökki rannassa. Avaamme sen kahdelle tai kolmelle projektille vuodessa.',
        'フィンランド・ラップランド、イナリの古い森の湖畔に一棟だけ建つオフグリッドのAフレーム。薪ストーブ、太陽光発電、岸辺のサウナ小屋。年に2、3件のプロジェクトだけを迎えます。',
        '芬兰拉普兰伊纳里，古老森林中湖畔独立的离网A字形木屋。柴火炉、太阳能、岸边的桑拿小屋。每年只接待两三个项目。',
        '핀란드 라플란드 이나리, 오래된 숲속 호숫가에 홀로 선 오프그리드 A프레임. 장작 스토브, 태양광 전기, 물가의 사우나 오두막. 한 해에 두세 개의 프로젝트만 맞이합니다.',
        'كوخ على شكل حرف A خارج شبكة الكهرباء، وحيد في غابة عتيقة على ضفة بحيرة في إيناري، لابلاند الفنلندية. موقد حطب وطاقة شمسية وكوخ ساونا على الضفة. نستضيف فيه مشروعين أو ثلاثة في السنة.'),
    'Privacy notice | Lapland Whispers': (
        'Tietosuojaseloste | Lapland Whispers', 'プライバシーについて | Lapland Whispers', '隐私声明 | Lapland Whispers',
        '개인정보 안내 | Lapland Whispers', 'إشعار الخصوصية | Lapland Whispers'),
    'How Lapland Whispers handles the details you send through this website.': (
        'Miten Lapland Whispers käsittelee tämän sivuston kautta lähettämiäsi tietoja.',
        'このウェブサイトからお送りいただいた情報の取り扱いについて。',
        'Lapland Whispers 如何处理您通过本网站提交的信息。',
        '이 웹사이트로 보내주신 정보를 Lapland Whispers가 어떻게 다루는지 안내합니다.',
        'كيف تتعامل Lapland Whispers مع البيانات التي ترسلها عبر هذا الموقع.'),

    # ------------------------------------------------------------ header, footer, shared
    'Film': ('Filmi', 'フィルム', '影片', '필름', 'الفيلم'),
    'Sections': ('Osiot', 'セクション', '页面导航', '섹션', 'الأقسام'),
    'Language': ('Kieli', '言語', '语言', '언어', 'اللغة'),
    'Request dates': ('Kysy ajankohtaa', '日程を問い合わせる', '咨询日期', '일정 문의하기', 'اطلب تواريخك'),
    'Kilpisjärvi and Inari, Finnish Lapland': (
        'Kilpisjärvi ja Inari, Suomen Lappi', 'フィンランド・ラップランド、キルピスヤルヴィとイナリ', '芬兰拉普兰，基尔皮斯耶尔维与伊纳里',
        '핀란드 라플란드, 킬피스얘르비와 이나리', 'كيلبيسيارفي وإيناري، لابلاند الفنلندية'),
    'Live stream': ('Livekuva', 'ライブ配信', '实时直播', '라이브 영상', 'بث مباشر'),
    'Privacy': ('Tietosuoja', 'プライバシー', '隐私', '개인정보', 'الخصوصية'),
    'Privacy notice': ('Tietosuojaseloste', 'プライバシーについて', '隐私声明', '개인정보 안내', 'إشعار الخصوصية'),

    # ------------------------------------------------------------ home: film
    'Lapland Whispers film. Saana fell and the far north of Lapland through one year.': (
        'Lapland Whispers -filmi. Saana ja pohjoisin Lappi yhden vuoden aikana.',
        'Lapland Whispersのフィルム。サーナ山と最北のラップランド、その一年。',
        'Lapland Whispers 影片：萨纳山与拉普兰极北之地的一年。',
        'Lapland Whispers 필름. 사나산과 라플란드 최북단의 한 해.',
        'فيلم Lapland Whispers: جبل سانا وأقصى شمال لابلاند على مدار عام.'),
    'The quiet side of Lapland.': ('Lapin hiljainen puoli.', 'ラップランドの、静かな側へ。', '拉普兰安静的一面。', '라플란드의 고요한 쪽.', 'الجانب الهادئ من لابلاند.'),
    'Two private houses in the far north of Finland. No resort, no queues, no tour buses. A fell, a frozen lake and the sky.': (
        'Kaksi yksityistä taloa Suomen pohjoisimmassa kolkassa. Ei hotellialuetta, ei jonoja, ei turistibusseja. Tunturi, jäätynyt järvi ja taivas.',
        'フィンランド最北の地に佇む、二つのプライベートハウス。リゾートも、行列も、観光バスもありません。あるのは山と凍った湖、そして空だけ。',
        '芬兰极北的两座私人度假屋。没有度假村，没有排队，没有旅游大巴。只有山丘、冰湖和天空。',
        '핀란드 최북단의 프라이빗 하우스 두 채. 리조트도, 줄도, 관광버스도 없습니다. 산과 얼어붙은 호수, 그리고 하늘뿐입니다.',
        'منزلان خاصان في أقصى شمال فنلندا. لا منتجعات، لا طوابير، لا حافلات سياحية. جبل وبحيرة متجمدة وسماء.'),
    'Watch the film with sound': ('Katso filmi äänen kanssa', '音声つきでフィルムを見る', '有声观看影片', '소리와 함께 필름 보기', 'شاهد الفيلم بالصوت'),
    'Lapland through one year. 2 min 2 s.': ('Lapin vuosi. 2 min 2 s.', 'ラップランドの一年。2分2秒。', '拉普兰的一年。2分2秒。', '라플란드의 한 해. 2분 2초.', 'لابلاند على مدار عام. دقيقتان وثانيتان.'),

    # ------------------------------------------------------------ home: the question
    'Do you want to just visit Lapland,': ('Haluatko vain käydä Lapissa', 'ラップランドを、ただ訪れますか。', '您只想到此一游，', '라플란드를 그저 다녀가시겠습니까,', 'هل تريد أن تزور لابلاند فحسب،'),
    'or immerse yourself in it?': ('vai uppoutua siihen?', 'それとも、深く浸りますか。', '还是想真正沉浸在拉普兰？', '아니면 그 안에 깊이 머무시겠습니까?', 'أم أن تنغمس فيها؟'),
    'Most travellers meet Lapland in Rovaniemi or Levi: Santa Claus Village, resort streets, an aurora hunt by coach. That Lapland is real, and it is good at what it does.': (
        'Useimmat kohtaavat Lapin Rovaniemellä tai Levillä: Joulupukin Pajakylä, hiihtokeskuksen kadut, revontuliretki bussilla. Sekin Lappi on totta, ja se osaa asiansa.',
        '多くの旅人が出会うのは、ロヴァニエミやレヴィのラップランドです。サンタクロース村、リゾートの街並み、バスで行くオーロラ観賞。それも本物のラップランドで、その役割を見事に果たしています。',
        '多数旅行者在罗瓦涅米或列维认识拉普兰：圣诞老人村、度假区的街道、乘大巴追极光。那也是真实的拉普兰，而且它做得很好。',
        '대부분의 여행자는 로바니에미나 레비에서 라플란드를 만납니다. 산타클로스 마을, 리조트 거리, 버스를 타고 떠나는 오로라 투어. 그것도 진짜 라플란드이고, 제 몫을 훌륭히 해냅니다.',
        'يتعرّف معظم المسافرين على لابلاند في روفانييمي أو ليفي: قرية سانتا كلوز، وشوارع المنتجعات، ورحلات الشفق القطبي بالحافلة. تلك لابلاند حقيقية أيضًا، وهي تُحسن ما تقدّمه.'),
    'Ours starts further north, where the forest gives way to open fell. One house, nobody else in it, and a day with nothing on it but the light.': (
        'Meidän Lappimme alkaa pohjoisempaa, sieltä missä metsä vaihtuu avotunturiksi. Yksi talo, ei muita vieraita, ja päivä, jossa ei ole ohjelmassa muuta kuin valo.',
        '私たちのラップランドは、さらに北、森が途切れて山肌がひらけるところから始まります。家は一棟、ほかに誰もいません。一日の予定は、光だけ。',
        '我们的拉普兰始于更北的地方，森林在那里让位于开阔的山野。一座房子，没有别的客人；一天的行程里，只有光。',
        '우리의 라플란드는 더 북쪽, 숲이 끝나고 탁 트인 산이 시작되는 곳에서 시작됩니다. 집 한 채, 다른 손님은 없고, 하루의 일정은 오직 빛뿐입니다.',
        'أما لابلاند التي نعرفها فتبدأ أبعد شمالًا، حيث تنحسر الغابة أمام الجبال المكشوفة. منزل واحد لا يشارككم فيه أحد، ويوم ليس في جدوله سوى الضوء.'),

    # ------------------------------------------------------------ home: one day in December
    'Saana fell in deep blue twilight, its summit just catching pink light': (
        'Saana sinisessä hämärässä, huippu saa juuri vaaleanpunaista valoa', '青い薄明のなかのサーナ山。山頂だけが淡い桃色に染まる', '深蓝暮光中的萨纳山，山顶刚刚染上粉色', '짙푸른 여명 속의 사나산, 정상에 막 분홍빛이 닿은 모습', 'جبل سانا في زرقة الغسق وقمته يلامسها ضوء وردي'),
    '09:39': ('9.39', '9:39', '09:39', '09:39', '09:39'),
    'First colour on Saana. The sun itself will not rise today.': (
        'Ensimmäinen väri Saanalla. Aurinko ei tänään nouse.', 'サーナ山に最初の色。今日、太陽は昇りません。', '萨纳山上的第一抹颜色。今天太阳不会升起。', '사나산에 닿은 첫 빛깔. 오늘 해는 뜨지 않습니다.', 'أول لون على سانا. الشمس نفسها لن تشرق اليوم.'),
    'Saana, 1,029 m, from above the village. 14 December 2026.': (
        'Saana, 1 029 m, kylän yläpuolelta. 14.12.2026.', 'サーナ山、標高1,029m。村の上空から。2026年12月14日。', '萨纳山，海拔1029米，摄于村庄上空。2026年12月14日。', '사나산, 해발 1,029m, 마을 위에서. 2026년 12월 14일.', 'سانا، 1029 مترًا، من فوق القرية. 14 ديسمبر 2026.'),
    'A thin crescent moon in a rose and violet sky above the frozen lake and the fells': (
        'Ohut kuunsirppi roosan ja violetin sävyisellä taivaalla jäätyneen järven ja tuntureiden yllä', '凍った湖と山並みの上、薔薇色と菫色の空に浮かぶ細い三日月', '冰湖与群山之上，玫瑰色与紫色天空中的一弯细月', '얼어붙은 호수와 산 위, 장밋빛과 보랏빛 하늘에 뜬 가느다란 초승달', 'هلال رقيق في سماء وردية وبنفسجية فوق البحيرة المتجمدة والجبال'),
    'A thin moon over the frozen lake.': ('Ohut kuu jäätyneen järven yllä.', '凍った湖の上に、細い月。', '冰湖上空的一弯细月。', '얼어붙은 호수 위의 가는 달.', 'قمر رقيق فوق البحيرة المتجمدة.'),
    '14 December 2026.': ('14.12.2026.', '2026年12月14日。', '2026年12月14日。', '2026년 12월 14일.', '14 ديسمبر 2026.'),
    'Saana glowing pink in the last light above the lit windows of Kilpisjärvi village': (
        'Saana hehkuu vaaleanpunaisena viimeisessä valossa Kilpisjärven kylän valaistujen ikkunoiden yllä', 'キルピスヤルヴィ村の窓明かりの向こう、最後の光に桃色に輝くサーナ山', '基尔皮斯耶尔维村的灯火之上，萨纳山在最后的光线中泛着粉色', '불 켜진 킬피스얘르비 마을 창문 위로 마지막 빛에 분홍빛으로 물든 사나산', 'سانا يتوهّج ورديًا في آخر ضوء فوق نوافذ قرية كيلبيسيارفي المضاءة'),
    'The last colour leaves Saana.': ('Viimeinen väri jättää Saanan.', '最後の色が、サーナ山を離れていく。', '最后一抹颜色离开萨纳山。', '마지막 빛깔이 사나산을 떠납니다.', 'آخر الألوان يغادر سانا.'),
    'Kilpisjärvi village below. 14 December 2026.': ('Alhaalla Kilpisjärven kylä. 14.12.2026.', '下に見えるのはキルピスヤルヴィ村。2026年12月14日。', '下方是基尔皮斯耶尔维村。2026年12月14日。', '아래는 킬피스얘르비 마을. 2026년 12월 14일.', 'قرية كيلبيسيارفي في الأسفل. 14 ديسمبر 2026.'),
    'A green band of northern lights over snow-covered Saana, the village lights at its foot': (
        'Vihreä revontulivyö lumisen Saanan yllä, kylän valot sen juurella', '雪に覆われたサーナ山にかかる緑のオーロラ。麓には村の灯り', '积雪的萨纳山上空一道绿色极光，山脚是村庄的灯火', '눈 덮인 사나산 위의 초록빛 오로라 띠, 산기슭의 마을 불빛', 'شريط أخضر من الشفق القطبي فوق سانا المكسو بالثلج وأضواء القرية عند سفحه'),
    'By three in the afternoon it is night.': ('Kolmelta iltapäivällä on yö.', '午後三時には、もう夜。', '下午三点，已是黑夜。', '오후 세 시면 이미 밤입니다.', 'في الثالثة بعد الظهر يحلّ الليل.'),
    'Northern lights over Saana and the village. 18 December 2026.': (
        'Revontulet Saanan ja kylän yllä. 18.12.2026.', 'サーナ山と村の上のオーロラ。2026年12月18日。', '萨纳山与村庄上空的极光。2026年12月18日。', '사나산과 마을 위의 오로라. 2026년 12월 18일.', 'الشفق القطبي فوق سانا والقرية. 18 ديسمبر 2026.'),
    "See tonight's sky, live from the house": ('Katso tämän illan taivas suorana talolta', '今夜の空を、家からのライブ映像で', '从房子直播，看今晚的天空', '집에서 생중계하는 오늘 밤 하늘 보기', 'شاهد سماء الليلة مباشرة من المنزل'),
    'The kitchen island and leather chairs at night, a fire burning in the hanging fireplace': (
        'Keittiösaareke ja nahkatuolit illalla, tuli palaa riipputakassa', '夜のキッチンアイランドと革の椅子。吊り下げ式の暖炉に火が燃えている', '夜晚的厨房中岛与皮椅，悬挂式壁炉里燃着火', '밤의 주방 아일랜드와 가죽 의자, 매달린 벽난로에서 타오르는 불', 'جزيرة المطبخ والكراسي الجلدية ليلًا، ونار مشتعلة في الموقد المعلّق'),
    'Evening': ('Ilta', '夕べ', '傍晚', '저녁', 'المساء'),
    'Light the fire. There is nowhere you need to be.': ('Sytytä tuli. Sinun ei tarvitse olla missään.', '火を灯す。行かなければならない場所は、どこにもない。', '点起炉火。您不必赶去任何地方。', '불을 지피세요. 가야 할 곳은 어디에도 없습니다.', 'أشعل النار. لا مكان عليك أن تكون فيه.'),
    'Kitchen and living room. 17 December 2026.': ('Keittiö ja olohuone. 17.12.2026.', 'キッチンとリビング。2026年12月17日。', '厨房与客厅。2026年12月17日。', '주방과 거실. 2026년 12월 17일.', 'المطبخ وغرفة المعيشة. 17 ديسمبر 2026.'),
    'The house lit from within at night, bands of northern lights and a bright star above it, frosted birches beside it': (
        'Talo yöllä sisältä valaistuna, yllä revontulia ja kirkas tähti, vieressä huurteisia koivuja', '夜、内側から灯る家。頭上にオーロラの帯と明るい星、傍らに霜をまとった白樺', '夜里灯火通明的房子，上空是极光与一颗亮星，旁边是挂霜的桦树', '안에서 불을 밝힌 밤의 집, 그 위의 오로라와 밝은 별, 옆에는 서리 내린 자작나무', 'المنزل مضاء من الداخل ليلًا، وفوقه أشرطة الشفق ونجم ساطع، وبجانبه أشجار بتولا يكسوها الصقيع'),
    'Night': ('Yö', '夜', '夜', '밤', 'الليل'),
    "Some nights, this. Nobody can promise it, and we won't.": (
        'Joinakin öinä tämä. Kukaan ei voi luvata sitä, emmekä mekään lupaa.', '夜によっては、これが見えます。約束は誰にもできません。私たちもいたしません。', '有些夜晚，会是这样。没有人能保证，我们也不会。', '어떤 밤에는 이런 하늘입니다. 누구도 약속할 수 없고, 저희도 약속하지 않습니다.', 'في بعض الليالي، هذا المشهد. لا أحد يستطيع أن يعد به، ونحن لا نعد.'),
    '17 December 2026. On dark, cloudless nights the aurora shows at Kilpisjärvi about three nights in four. Source: Finnish Meteorological Institute.': (
        '17.12.2026. Pimeinä ja pilvettöminä öinä revontulet näkyvät Kilpisjärvellä noin kolmena yönä neljästä. Lähde: Ilmatieteen laitos.',
        '2026年12月17日。暗く雲のない夜なら、キルピスヤルヴィでは4晩のうち約3晩でオーロラが現れます。出典：フィンランド気象研究所。',
        '2026年12月17日。在黑暗无云的夜晚，基尔皮斯耶尔维大约每四晚有三晚可见极光。来源：芬兰气象研究所。',
        '2026년 12월 17일. 어둡고 구름 없는 밤이면 킬피스얘르비에서는 나흘 중 약 사흘 밤 오로라가 나타납니다. 출처: 핀란드 기상연구소.',
        '17 ديسمبر 2026. في الليالي المظلمة الصافية يظهر الشفق في كيلبيسيارفي نحو ثلاث ليالٍ من كل أربع. المصدر: المعهد الفنلندي للأرصاد الجوية.'),
    'Columns of light rising into a starry sky behind the lit house, frost-covered birches on both sides': (
        'Valopylväitä kohoaa tähtitaivaalle valaistun talon takana, huurteisia koivuja molemmin puolin', '灯りのともる家の背後、星空へ立ちのぼる光の柱。両脇に霜をまとった白樺', '灯火中的房子背后，光柱升入星空，两侧是挂霜的桦树', '불 켜진 집 뒤로 별이 뜬 하늘에 솟은 빛기둥, 양옆의 서리 덮인 자작나무', 'أعمدة من الضوء ترتفع إلى سماء مرصّعة بالنجوم خلف المنزل المضاء، وعلى الجانبين أشجار بتولا يكسوها الصقيع'),
    'Cold nights': ('Pakkasyöt', '凍てつく夜', '严寒之夜', '추운 밤', 'ليالي الصقيع'),
    'Light pillars. Ice crystals in the air stand the village lights on end.': (
        'Valopylväitä. Ilman jääkiteet nostavat kylän valot pystyyn.', '光の柱。空気中の氷の結晶が、村の灯りをまっすぐに立ち上がらせます。', '光柱。空气中的冰晶，让村庄的灯火直立起来。', '빛기둥. 공기 중의 얼음 결정이 마을 불빛을 곧추세웁니다.', 'أعمدة ضوئية. بلورات الجليد في الهواء تجعل أضواء القرية تنتصب عاليًا.'),
    'Behind the house. 14 December 2026.': ('Talon takana. 14.12.2026.', '家の裏手。2026年12月14日。', '房子背后。2026年12月14日。', '집 뒤편. 2026년 12월 14일.', 'خلف المنزل. 14 ديسمبر 2026.'),

    # ------------------------------------------------------------ home: the house
    'The house under Saana': ('Talo Saanan juurella', 'サーナ山の麓の家', '萨纳山下的房子', '사나산 아래의 집', 'المنزل عند سفح سانا'),
    'A newly built log villa. Dark timber outside, stone and a fire inside, glass on the side that faces Saana. The village is minutes away.': (
        'Uusi hirsihuvila. Ulkona tummaa puuta, sisällä kiveä ja tuli, Saanan puolella lasia. Kylä on muutaman minuutin päässä.',
        '新築のログヴィラ。外は黒い木、内には石と火、サーナ山に向く側はガラス。村までは数分です。',
        '新建的原木别墅。外面是深色木材，里面是石材与炉火，朝向萨纳山的一侧是玻璃。村庄就在几分钟之外。',
        '새로 지은 통나무 빌라. 밖은 짙은 목재, 안은 돌과 불, 사나산을 향한 쪽은 유리입니다. 마을까지는 몇 분 거리입니다.',
        'فيلا خشبية حديثة البناء. خشب داكن في الخارج، وحجر ونار في الداخل، وزجاج في الجهة المطلّة على سانا. القرية على بُعد دقائق.'),
    'Guests': ('Vieraita', '定員', '入住人数', '인원', 'الضيوف'),
    'Six': ('Kuusi', '6名', '六人', '6명', 'ستة'),
    'Bedrooms': ('Makuuhuoneita', '寝室', '卧室', '침실', 'غرف النوم'),
    'Two, and a sleeping loft': ('Kaksi ja makuuparvi', '2室とロフト', '两间，另有睡眠阁楼', '2개와 침실 다락', 'غرفتان وعلّية للنوم'),
    'Size': ('Koko', '広さ', '面积', '면적', 'المساحة'),
    '91 m² on two floors': ('91 m² kahdessa kerroksessa', '91㎡、2フロア', '91平方米，两层', '91㎡, 2개 층', '91 م² على طابقين'),
    'Outside': ('Ulkona', '屋外', '室外', '실외', 'في الخارج'),
    'Hot tub, glazed terraces': ('Palju, lasitetut terassit', '屋外ホットタブ、ガラス張りのテラス', '户外热水浴池、玻璃露台', '온수 욕조, 유리 테라스', 'حوض ماء ساخن وشرفات زجاجية'),
    'dt|Inside': ('Sisällä', '屋内', '室内', '실내', 'في الداخل'),
    'Fireplace, kitchen': ('Takka, keittiö', '暖炉、キッチン', '壁炉、厨房', '벽난로, 주방', 'مدفأة ومطبخ'),
    'The outdoor hot tub on its deck in blue dusk, Saana fell pink beyond the birches': (
        'Ulkopalju terassilla sinisessä hämärässä, Saana vaaleanpunaisena koivujen takana', '青い夕暮れのデッキにある屋外ホットタブ。白樺の向こうに桃色のサーナ山', '蓝色暮光中露台上的户外热水浴池，桦树之后是粉色的萨纳山', '푸른 해질녘 데크 위의 야외 온수 욕조, 자작나무 너머 분홍빛 사나산', 'حوض الماء الساخن على منصته في زرقة الغسق، وسانا وردي خلف أشجار البتولا'),
    'Hot tub, facing Saana': ('Palju, näkymä Saanalle', 'サーナ山に向くホットタブ', '面向萨纳山的热水浴池', '사나산을 마주한 온수 욕조', 'حوض الماء الساخن مقابل سانا'),
    'Bed under the timber gable of the sleeping loft': ('Sänky makuuparven puisen päädyn alla', 'ロフトの木の切妻屋根の下に置かれたベッド', '睡眠阁楼木质山墙下的床', '침실 다락의 목재 박공 아래 놓인 침대', 'سرير تحت السقف الخشبي المائل لعلّية النوم'),
    'Sleeping loft': ('Makuuparvi', 'ロフトの寝室', '睡眠阁楼', '침실 다락', 'علّية النوم'),
    'Bedroom with a floor-to-ceiling window onto the snow': ('Makuuhuone, jossa lattiasta kattoon ulottuva ikkuna lumiseen maisemaan', '雪景色に面した床から天井までの窓がある寝室', '卧室，落地窗外是雪景', '눈 풍경이 보이는 통창이 있는 침실', 'غرفة نوم بنافذة من الأرض إلى السقف تطل على الثلج'),
    'Bedroom': ('Makuuhuone', '寝室', '卧室', '침실', 'غرفة النوم'),
    'Bathroom in dark stone with a lit mirror': ('Tumma kivinen kylpyhuone ja valaistu peili', '黒い石のバスルームと灯りのついた鏡', '深色石材浴室与带灯的镜子', '어두운 돌로 마감한 욕실과 조명 거울', 'حمّام بحجر داكن ومرآة مضاءة'),
    'Bathroom': ('Kylpyhuone', 'バスルーム', '浴室', '욕실', 'الحمّام'),

    # ------------------------------------------------------------ home: second house, credits
    'From the air at dusk: a lit A-frame cabin and its sauna cabin alone in snow-covered forest, smoke rising from the chimney': (
        'Ilmakuva hämärässä: valaistu A-talo ja saunamökki yksin lumisessa metsässä, savu nousee piipusta', '夕暮れの空撮。雪の森に、灯りのともるAフレームとサウナ小屋だけが建ち、煙突から煙が昇る', '黄昏航拍：积雪森林中独立的A字形木屋与桑拿小屋亮着灯，烟囱升起炊烟', '해질녘 항공 사진: 눈 덮인 숲에 홀로 불을 밝힌 A프레임과 사우나 오두막, 굴뚝에서 피어오르는 연기', 'من الجو عند الغسق: كوخ مضاء على شكل حرف A وكوخ الساونا وحيدان في غابة مكسوة بالثلج، والدخان يتصاعد من المدخنة'),
    'The second house': ('Toinen talo', '二つ目の家', '第二座房子', '두 번째 집', 'المنزل الثاني'),
    'h1|Inari': ('Inari', 'イナリ', '伊纳里', '이나리', 'إيناري'),
    'h2|Inari': ('Inari', 'イナリ', '伊纳里', '이나리', 'إيناري'),
    'An off-grid A-frame alone in old forest, on the shore of a lake. We open it two or three times a year.': (
        'A-talo sähköverkon ulkopuolella, yksin vanhassa metsässä järven rannalla. Avaamme sen kaksi tai kolme kertaa vuodessa.',
        '古い森の中、湖のほとりにぽつんと建つオフグリッドのAフレーム。扉を開くのは、年に2、3回だけです。',
        '古老森林中、湖岸边独自伫立的离网A字形木屋。我们每年只开放两三次。',
        '오래된 숲속 호숫가에 홀로 선 오프그리드 A프레임. 한 해에 두세 번만 문을 엽니다.',
        'كوخ على شكل حرف A خارج شبكة الكهرباء، وحيد في غابة عتيقة على ضفة بحيرة. نفتحه مرتين أو ثلاثًا في السنة.'),
    'See the second house': ('Katso toinen talo', '二つ目の家を見る', '看看第二座房子', '두 번째 집 보기', 'تعرّف على المنزل الثاني'),
    'A private house': ('Yksityinen talo', '一軒の私邸', '一座私宅', '개인의 집', 'منزل خاص'),
    'This is a private house, not a hotel. There is no reception, no butler and no chef. There is a key, a warm house and a host who answers personally.': (
        'Tämä on yksityinen talo, ei hotelli. Täällä ei ole vastaanottoa, hovimestaria eikä kokkia. On avain, lämmin talo ja isäntä, joka vastaa itse.',
        'ここはホテルではなく、一軒の私邸です。フロントも、バトラーも、シェフもいません。あるのは鍵と、暖かい家と、自らお返事するホストです。',
        '这是一座私宅，不是酒店。没有前台，没有管家，也没有厨师。有的是一把钥匙、一座温暖的房子，和一位亲自回复您的主人。',
        '이곳은 호텔이 아니라 개인의 집입니다. 프런트도, 집사도, 셰프도 없습니다. 열쇠 하나와 따뜻한 집, 그리고 직접 답하는 호스트가 있습니다.',
        'هذا منزل خاص وليس فندقًا. لا استقبال هنا ولا خادم ولا طاهٍ. هناك مفتاح ومنزل دافئ ومضيف يردّ عليكم بنفسه.'),
    'If you want a concierge on call, we are the wrong place, and we would rather say so now.': (
        'Jos kaipaat conciergea, olemme väärä paikka, ja sanomme sen mieluummin nyt.',
        'いつでも呼べるコンシェルジュをお望みなら、ここは合いません。それを先にお伝えしておきたいのです。',
        '如果您需要随叫随到的礼宾服务，这里并不合适，我们宁愿现在就说明白。',
        '언제든 부를 수 있는 컨시어지를 원하신다면 이곳은 맞지 않습니다. 그 말씀을 미리 드리고 싶습니다.',
        'إن كنتم تريدون خدمة كونسيرج تحت الطلب فلسنا المكان المناسب، ونفضّل أن نقول ذلك الآن.'),
    'Getting here': ('Saapuminen', 'アクセス', '如何抵达', '오시는 길', 'كيفية الوصول'),
    'Fly to': ('Lennä', '空港', '飞往', '도착 공항', 'المطار'),
    'Tromsø, Norway': ('Tromssaan, Norjaan', 'ノルウェー、トロムソ', '挪威特罗姆瑟', '노르웨이 트롬쇠', 'ترومسو، النرويج'),
    'By road': ('Ajomatka', '車で', '车程', '차로', 'بالسيارة'),
    'Two to two and a half hours': ('2–2,5 tuntia', '2時間から2時間半', '两到两个半小时', '2시간에서 2시간 반', 'ساعتان إلى ساعتين ونصف'),
    'Border': ('Raja', '国境', '边境', '국경', 'الحدود'),
    'Inside Schengen. Carry ID.': ('Schengen-alueen sisällä. Ota henkilötodistus mukaan.', 'シェンゲン圏内。パスポートをご携帯ください。', '申根区内。请随身携带护照。', '솅겐 지역 내. 여권을 지참하세요.', 'داخل منطقة شنغن. احملوا جواز السفر.'),
    'Transfer': ('Kuljetus', '移動手段', '交通', '이동', 'التنقّل'),
    'Rental car or pre-booked taxi': ('Vuokra-auto tai ennakkoon varattu taksi', 'レンタカーまたは事前予約のタクシー', '租车或提前预订的出租车', '렌터카 또는 예약 택시', 'سيارة مستأجرة أو تاكسي محجوز مسبقًا'),

    # ------------------------------------------------------------ forms
    'Request your dates': ('Kysy ajankohtaa', 'ご希望の日程をお知らせください', '咨询您的日期', '원하시는 일정을 알려주세요', 'اطلب تواريخك'),
    'Tell us when you would like to come and who is travelling. We reply personally with availability and a price for your dates.': (
        'Kerro, milloin haluaisit tulla ja keitä on matkassa. Vastaamme itse ja kerromme, onko talo vapaa ja mitä ajankohtasi maksaa.',
        'ご希望の時期と、ご一緒される方をお知らせください。空き状況とその日程の料金を、私たちが直接お返事します。',
        '请告诉我们您想何时来、与谁同行。我们会亲自回复，告知是否有空房以及您所选日期的价格。',
        '언제, 누구와 오고 싶으신지 알려주세요. 이용 가능 여부와 해당 일정의 요금을 저희가 직접 답해 드립니다.',
        'أخبرونا متى تودّون القدوم ومن سيسافر معكم. نردّ عليكم شخصيًا بالمواعيد المتاحة والسعر لتواريخكم.'),
    'Or write to': ('Tai kirjoita osoitteeseen', 'メールでも承ります：', '或写信至', '이메일로도 보내실 수 있습니다:', 'أو راسلونا على'),
    'Name': ('Nimi', 'お名前', '姓名', '이름', 'الاسم'),
    'Email': ('Sähköposti', 'メールアドレス', '电子邮箱', '이메일', 'البريد الإلكتروني'),
    'House': ('Talo', '家', '房子', '집', 'المنزل'),
    'Inari, by arrangement': ('Inari, sopimuksen mukaan', 'Inari（要相談）', 'Inari（需另行商定）', 'Inari (별도 협의)', 'Inari، بالاتفاق'),
    'label|Guests': ('Vieraita', '人数', '人数', '인원', 'عدد الضيوف'),
    'Preferred dates': ('Toivottu ajankohta', 'ご希望の日程', '希望的日期', '희망 일정', 'التواريخ المفضلة'),
    'Country': ('Maa', '国', '国家/地区', '국가', 'البلد'),
    'Leave this empty': ('Jätä tämä tyhjäksi', 'この欄は空のままにしてください', '请将此处留空', '이 칸은 비워 두세요', 'اترك هذا الحقل فارغًا'),
    'We use these details only to answer you.': ('Käytämme tietoja vain vastataksemme sinulle.', 'ご入力いただいた情報は、お返事のためにのみ使用します。', '这些信息仅用于回复您。', '입력하신 정보는 답변을 드리는 데에만 사용합니다.', 'نستخدم هذه البيانات للردّ عليكم فقط.'),
    'Send request': ('Lähetä kysely', '送信する', '发送咨询', '문의 보내기', 'أرسل الطلب'),

    # ------------------------------------------------------------ inari
    'Propose a project': ('Ehdota projektia', '企画を提案する', '提出您的计划', '프로젝트 제안하기', 'اقترح مشروعًا'),
    'An off-grid A-frame alone in old forest, on the shore of a lake. No neighbours, no mains power, no road in winter.': (
        'A-talo sähköverkon ulkopuolella, yksin vanhassa metsässä järven rannalla. Ei naapureita, ei verkkovirtaa, ei tietä talvella.',
        '古い森の中、湖のほとりにぽつんと建つオフグリッドのAフレーム。隣人も、電力網も、冬の道もありません。',
        '古老森林中、湖岸边独自伫立的离网A字形木屋。没有邻居，没有电网，冬天也没有路。',
        '오래된 숲속 호숫가에 홀로 선 오프그리드 A프레임. 이웃도, 전력망도, 겨울 길도 없습니다.',
        'كوخ على شكل حرف A خارج شبكة الكهرباء، وحيد في غابة عتيقة على ضفة بحيرة. لا جيران، ولا كهرباء عامة، ولا طريق في الشتاء.'),
    'Here you make the day yourself: wood in the stove, sun on the panels, water from the well.': (
        'Täällä päivän tekee itse: puita uuniin, aurinkoa paneeleihin, vettä kaivosta.',
        'ここでは、一日を自分の手でつくります。ストーブに薪を、パネルに陽を、井戸から水を。',
        '在这里，一天由您亲手打造：炉中的柴，板上的阳光，井里的水。',
        '여기서는 하루를 직접 만듭니다. 스토브에는 장작을, 패널에는 햇빛을, 우물에서는 물을.',
        'هنا تصنعون يومكم بأنفسكم: حطب في الموقد، وشمس على الألواح، وماء من البئر.'),
    'The cabin stands on its own shore, with no neighbours and no mains electricity. It is not rented by the night.': (
        'Mökki seisoo omalla rannallaan ilman naapureita ja verkkosähköä. Sitä ei vuokrata öiksi.',
        '小屋は専用の岸辺に建ち、隣家も電力網もありません。一泊単位での貸し出しはしていません。',
        '木屋坐落在自己的湖岸上，没有邻居，也没有市电。它不按晚出租。',
        '오두막은 전용 물가에 서 있으며, 이웃도 전력망도 없습니다. 하룻밤 단위로는 빌려드리지 않습니다.',
        'يقف الكوخ على ضفته الخاصة، بلا جيران وبلا كهرباء عامة. ولا يؤجَّر بالليلة.'),
    'Each year we host two or three projects here: shoots, workshops, small retreats. People for whom the silence is part of the work.': (
        'Joka vuosi otamme tänne kaksi tai kolme projektia: kuvauksia, työpajoja, pieniä retriittejä. Ihmisiä, joille hiljaisuus on osa työtä.',
        '毎年ここに迎えるのは、2、3件のプロジェクトだけ。撮影、ワークショップ、小さなリトリート。静けさが仕事の一部である人たちのための場所です。',
        '每年我们在这里接待两三个项目：拍摄、工作坊、小型静修。来的都是把寂静当作工作一部分的人。',
        '해마다 이곳에서 두세 개의 프로젝트를 맞이합니다. 촬영, 워크숍, 작은 리트릿. 고요함이 작업의 일부인 사람들입니다.',
        'نستضيف هنا كل عام مشروعين أو ثلاثة: جلسات تصوير، وورش عمل، وخلوات صغيرة. لأناس يعدّون الصمت جزءًا من عملهم.'),
    'The living room in daylight: pale timber walls, a white sofa, a sheepskin chair and tall windows onto the snow': (
        'Olohuone päivänvalossa: vaaleat puuseinät, valkoinen sohva, lampaantaljatuoli ja korkeat ikkunat lumiseen maisemaan', '昼の光のリビング。淡い木の壁、白いソファ、羊毛皮の椅子、雪景色に面した高い窓', '日光下的客厅：浅色木墙、白色沙发、羊皮椅，高窗外是雪', '낮 빛이 드는 거실: 밝은 목재 벽, 흰 소파, 양털 의자, 눈이 보이는 높은 창', 'غرفة المعيشة في ضوء النهار: جدران خشبية فاتحة وأريكة بيضاء وكرسي من فرو الغنم ونوافذ عالية تطل على الثلج'),
    'Inside': ('Sisällä', '室内', '室内', '실내', 'في الداخل'),
    'One large room for living and cooking. Daylight does the rest.': (
        'Yksi iso huone oleskeluun ja ruoanlaittoon. Päivänvalo hoitaa loput.', '暮らしと料理のための、大きな一部屋。あとは陽の光にまかせます。', '起居与烹饪共用一间大屋，其余交给日光。', '생활하고 요리하는 큰 방 하나. 나머지는 햇빛이 합니다.', 'غرفة واحدة كبيرة للمعيشة والطهي، وضوء النهار يتكفّل بالباقي.'),
    'Living room.': ('Olohuone.', 'リビング。', '客厅。', '거실.', 'غرفة المعيشة.'),
    'A white wood-burning range against dark red tiles, firewood stacked beside it': (
        'Valkoinen puuhella tummanpunaisten laattojen edessä, vieressä polttopuita', '深い赤のタイルを背にした白い薪の調理ストーブと、積まれた薪', '深红色瓷砖前的白色柴火灶，旁边堆着木柴', '짙은 붉은색 타일 앞의 흰 장작 레인지와 옆에 쌓인 장작', 'موقد حطب أبيض أمام بلاط أحمر داكن وبجانبه حطب مكدّس'),
    'Heat': ('Lämpö', '暖', '供暖', '난방', 'التدفئة'),
    'The wood stove heats the house and cooks the dinner.': ('Puuhella lämmittää talon ja kypsentää illallisen.', '薪ストーブが家を暖め、夕食もつくります。', '柴火炉既暖房子，也煮晚餐。', '장작 스토브가 집을 데우고 저녁도 짓습니다.', 'موقد الحطب يدفئ المنزل ويطهو العشاء.'),
    'Kitchen.': ('Keittiö.', 'キッチン。', '厨房。', '주방.', 'المطبخ.'),
    'A bed under the roof, facing a picture window full of snow-covered pines': (
        'Sänky katon alla, edessä maisemaikkuna täynnä lumisia mäntyjä', '屋根の下のベッド。正面の大きな窓いっぱいに雪をかぶった松', '屋顶下的床，正对满是雪松的观景窗', '지붕 아래 침대, 눈 덮인 소나무로 가득한 전망창을 마주한 모습', 'سرير تحت السقف أمام نافذة واسعة تملؤها أشجار صنوبر مكسوة بالثلج'),
    'Sleep': ('Uni', '眠り', '睡眠', '잠자리', 'النوم'),
    'A loft with a double bed. A separate bedroom with another.': (
        'Parvella parivuode, erillisessä makuuhuoneessa toinen.', 'ロフトにダブルベッド。別の寝室にもう一台。', '阁楼有一张双人床，独立卧室里还有一张。', '다락에 더블 침대 하나, 별도 침실에 또 하나.', 'علّية بسرير مزدوج، وغرفة نوم منفصلة بسرير آخر.'),
    'Under the roof.': ('Katon alla.', '屋根の下。', '屋顶之下。', '지붕 아래.', 'تحت السقف.'),
    'Inside the dark timber sauna: a wood stove with a fire in it, and a window onto the frozen lake': (
        'Tumma puusauna sisältä: kiukaassa palaa tuli, ikkunasta näkyy jäätynyt järvi', '黒い木のサウナの中。火の入った薪ストーブと、凍った湖に面した窓', '深色木质桑拿房内：炉火正燃，窗外是冰湖', '짙은 목재 사우나 내부: 불이 타는 장작 스토브와 얼어붙은 호수가 보이는 창', 'داخل الساونا الخشبية الداكنة: موقد حطب مشتعل ونافذة تطل على البحيرة المتجمدة'),
    'Sauna': ('Sauna', 'サウナ', '桑拿', '사우나', 'الساونا'),
    'The sauna has its own cabin by the shore, with room upstairs for two.': (
        'Saunalla on oma mökki rannassa, ja sen yläkerrassa nukkuu kaksi.', 'サウナは岸辺の独立した小屋に。2階には二人が眠れます。', '桑拿在岸边有自己的小屋，楼上可睡两人。', '사우나는 물가의 별채에 있고, 위층에서 두 사람이 잘 수 있습니다.', 'للساونا كوخها الخاص على الضفة، وفي طابقه العلوي متسع لشخصين.'),
    'Sauna cabin, looking at the lake.': ('Saunamökki, näkymä järvelle.', '湖を望むサウナ小屋。', '桑拿小屋，望向湖面。', '호수를 바라보는 사우나 오두막.', 'كوخ الساونا مطلًّا على البحيرة.'),
    'The sauna cabin at night among frost-covered trees, fire glowing in its window and sparks rising from the chimney': (
        'Saunamökki yöllä huurteisten puiden keskellä, tuli hehkuu ikkunassa ja kipinöitä nousee piipusta', '夜、霜をまとった木々に囲まれたサウナ小屋。窓に火が揺れ、煙突から火の粉が舞う', '夜里挂霜林木间的桑拿小屋，窗中火光，烟囱飞出火星', '밤, 서리 덮인 나무 사이의 사우나 오두막. 창에는 불빛이, 굴뚝에는 불티가 오르는 모습', 'كوخ الساونا ليلًا بين أشجار يكسوها الصقيع، والنار تتوهّج في نافذته والشرر يتصاعد من المدخنة'),
    'After dark': ('Pimeän tultua', '日が暮れて', '入夜之后', '어두워진 뒤', 'بعد حلول الظلام'),
    'The sauna, lit. Everything else is forest.': ('Sauna lämpiää. Kaikki muu on metsää.', 'サウナに灯り。あとはすべて、森。', '桑拿亮着灯，其余皆是森林。', '불 밝힌 사우나. 나머지는 모두 숲입니다.', 'الساونا مضاءة، وكل ما عداها غابة.'),
    'Sauna cabin.': ('Saunamökki.', 'サウナ小屋。', '桑拿小屋。', '사우나 오두막.', 'كوخ الساونا.'),
    'Before you ask': ('Ennen kuin kysyt', 'お問い合わせの前に', '在您询问之前', '문의하시기 전에', 'قبل أن تسألوا'),
    'This house asks something of you. Know what it is before you come.': (
        'Tämä talo vaatii jotain myös sinulta. Tiedä mitä, ennen kuin tulet.', 'この家は、訪れる人にも少しの働きを求めます。それが何かを、いらっしゃる前に知っておいてください。', '这座房子对您也有所要求。来之前，请先了解。', '이 집은 손님에게도 몫을 요구합니다. 오시기 전에 그것이 무엇인지 알아두세요.', 'هذا المنزل يطلب منكم شيئًا في المقابل. اعرفوا ما هو قبل أن تأتوا.'),
    'A wood stove. You keep it going.': ('Puuhella. Sinä pidät tulen yllä.', '薪ストーブ。火の番はご自身で。', '柴火炉。由您照看炉火。', '장작 스토브. 불은 직접 지키셔야 합니다.', 'موقد حطب. أنتم من يُبقيه مشتعلًا.'),
    'Power': ('Sähkö', '電気', '电力', '전기', 'الكهرباء'),
    'Solar panels and a battery bank': ('Aurinkopaneelit ja akusto', '太陽光パネルと蓄電池', '太阳能板与蓄电池组', '태양광 패널과 배터리', 'ألواح شمسية وبطاريات'),
    'Water': ('Vesi', '水', '用水', '물', 'الماء'),
    'From the well. By hand in winter.': ('Kaivosta. Talvella käsin.', '井戸から。冬は手で汲みます。', '取自水井。冬季需手工打水。', '우물에서. 겨울에는 손으로 긷습니다.', 'من البئر. يدويًا في الشتاء.'),
    'Beds': ('Vuoteet', 'ベッド', '床', '침대', 'الأسرّة'),
    'Three double beds': ('Kolme parivuodetta', 'ダブルベッド3台', '三张双人床', '더블 침대 3개', 'ثلاثة أسرّة مزدوجة'),
    'Road': ('Tie', '道', '道路', '길', 'الطريق'),
    'Unmaintained. Snowmobile in winter.': ('Ei kunnossapitoa. Talvella moottorikelkalla.', '整備なし。冬はスノーモービルで。', '无人养护。冬季乘雪地摩托。', '관리되지 않는 길. 겨울에는 스노모빌로.', 'بلا صيانة. بعربة الثلج في الشتاء.'),
    'Tell us what you would do here, when, and with how many people. We read every proposal ourselves and answer personally.': (
        'Kerro, mitä tekisit täällä, milloin ja kuinka monen kanssa. Luemme jokaisen ehdotuksen itse ja vastaamme henkilökohtaisesti.',
        'ここで何を、いつ、何名でなさりたいかをお聞かせください。すべてのご提案を私たち自身が読み、直接お返事します。',
        '请告诉我们您想在这里做什么、何时来、几个人。每一份提案我们都会亲自阅读并回复。',
        '이곳에서 무엇을, 언제, 몇 분이서 하고 싶으신지 알려주세요. 모든 제안을 저희가 직접 읽고 답해 드립니다.',
        'أخبرونا بما تودّون فعله هنا، ومتى، وكم عددكم. نقرأ كل اقتراح بأنفسنا ونردّ شخصيًا.'),
    'When': ('Milloin', '時期', '时间', '시기', 'متى'),
    'How many people': ('Kuinka monta henkeä', '人数', '人数', '인원', 'عدد الأشخاص'),
    'What do you have in mind?': ('Mitä sinulla on mielessä?', 'どのようなことをお考えですか？', '您有什么想法？', '어떤 계획이신가요?', 'ما الذي تفكرون فيه؟'),
    'Send proposal': ('Lähetä ehdotus', '提案を送る', '发送提案', '제안 보내기', 'أرسل الاقتراح'),

    # ------------------------------------------------------------ privacy
    'This notice explains what happens to the details you send us through this website. Updated 23 December 2026.': (
        'Tässä kerrotaan, mitä tapahtuu tiedoille, jotka lähetät meille tämän sivuston kautta. Päivitetty 23.12.2026.',
        'このページでは、本ウェブサイトからお送りいただいた情報の取り扱いについてご説明します。2026年12月23日更新。',
        '本声明说明您通过本网站发送给我们的信息将如何处理。更新于2026年12月23日。',
        '이 안내는 이 웹사이트를 통해 보내주신 정보가 어떻게 처리되는지 설명합니다. 2026년 12월 23일 업데이트.',
        'يوضح هذا الإشعار ما يحدث للبيانات التي ترسلونها إلينا عبر هذا الموقع. آخر تحديث: 23 ديسمبر 2026.'),
    'Who is responsible': ('Rekisterinpitäjä', '管理者', '责任方', '책임자', 'الجهة المسؤولة'),
    'Acar Concepts Oy (business ID 3610072-4), Kouvola, Finland, operates Lapland Whispers and is the controller of your personal data. Contact:': (
        'Lapland Whispersin toiminnasta vastaa Acar Concepts Oy (Y-tunnus 3610072-4), Kouvola, joka on henkilötietojesi rekisterinpitäjä. Yhteydenotot:',
        'Lapland Whispersは、Acar Concepts Oy（企業ID 3610072-4、フィンランド・コウヴォラ）が運営し、同社がお客様の個人データの管理者です。連絡先：',
        'Lapland Whispers 由 Acar Concepts Oy（企业编号 3610072-4，芬兰科沃拉）运营，该公司是您个人数据的控制者。联系方式：',
        'Lapland Whispers는 Acar Concepts Oy(사업자 번호 3610072-4, 핀란드 코우볼라)가 운영하며, 이 회사가 귀하의 개인정보 처리 책임자입니다. 연락처:',
        'تدير شركة Acar Concepts Oy (رقم السجل ⁦3610072-4⁩)، كوفولا، فنلندا، علامة Lapland Whispers، وهي المتحكّم في بياناتكم الشخصية. للتواصل:'),
    '.': ('.', '。', '。', '.', '.'),
    'What we collect and why': ('Mitä keräämme ja miksi', '収集する情報と目的', '我们收集什么以及原因', '수집하는 정보와 이유', 'ما الذي نجمعه ولماذا'),
    'When you send a request or a project proposal we receive what you type into the form: your name, email address, country, dates, group size and message. We also note the country the form was sent from. We use it to answer you and, if you book, to arrange your stay. The legal basis is taking steps at your request before entering into a contract.': (
        'Kun lähetät kyselyn tai projektiehdotuksen, saamme lomakkeeseen kirjoittamasi tiedot: nimen, sähköpostiosoitteen, maan, ajankohdan, ryhmän koon ja viestin. Käytämme niitä vastataksemme sinulle ja, jos varaat, majoituksesi järjestämiseen. Lisäksi tallennamme maan, josta lomake lähetettiin. Käsittelyn peruste on sopimusta edeltävien toimien toteuttaminen pyynnöstäsi.',
        'お問い合わせや企画のご提案をお送りいただくと、フォームにご入力いただいた内容（お名前、メールアドレス、国、日程、人数、メッセージ）を受け取ります。また、送信元の国も記録します。これらはお返事のため、またご予約の場合はご滞在の手配のために使用します。法的根拠は、契約締結前にご本人の求めに応じて行う措置です。',
        '当您发送咨询或项目提案时，我们会收到您在表单中填写的内容：姓名、电子邮箱、国家、日期、人数和留言，并记录表单发送时所在的国家。我们用它来回复您，并在您预订后安排住宿。法律依据是应您的要求在签订合同前采取的措施。',
        '문의나 프로젝트 제안을 보내시면 양식에 입력하신 이름, 이메일 주소, 국가, 일정, 인원, 메시지를 받으며, 양식이 전송된 국가도 함께 기록합니다. 이 정보는 답변을 드리고, 예약하시는 경우 숙박을 준비하는 데 사용합니다. 법적 근거는 계약 체결 전 귀하의 요청에 따른 조치입니다.',
        'عندما ترسلون طلبًا أو اقتراح مشروع نتلقى ما تكتبونه في النموذج: الاسم والبريد الإلكتروني والبلد والتواريخ وعدد الأشخاص والرسالة، ونسجّل أيضًا البلد الذي أُرسل منه النموذج. نستخدم ذلك للردّ عليكم، ولترتيب إقامتكم إذا حجزتم. والأساس القانوني هو اتخاذ خطوات بناءً على طلبكم قبل إبرام العقد.'),
    'How long we keep it': ('Kuinka kauan säilytämme tietoja', '保存期間', '保存多久', '보관 기간', 'مدة الاحتفاظ بها'),
    'Requests that do not lead to a booking are deleted within 24 months. Booking records are kept for as long as Finnish accounting law requires.': (
        'Kyselyt, jotka eivät johda varaukseen, poistetaan 24 kuukauden kuluessa. Varaustiedot säilytetään niin kauan kuin Suomen kirjanpitolaki edellyttää.',
        'ご予約に至らなかったお問い合わせは24か月以内に削除します。予約の記録は、フィンランドの会計法が定める期間保存します。',
        '未转化为预订的咨询将在24个月内删除。预订记录按芬兰会计法要求的期限保存。',
        '예약으로 이어지지 않은 문의는 24개월 이내에 삭제합니다. 예약 기록은 핀란드 회계법이 요구하는 기간 동안 보관합니다.',
        'تُحذف الطلبات التي لا تؤدي إلى حجز خلال 24 شهرًا. وتُحفظ سجلات الحجوزات للمدة التي يقتضيها قانون المحاسبة الفنلندي.'),
    'Who processes it': ('Kuka tietoja käsittelee', '処理を行う者', '由谁处理', '처리 업체', 'من يعالجها'),
    'The website and its form run on Cloudflare, and our email is hosted by Zoner in Finland. They process data on our behalf. Cloudflare may process data outside the EU under the EU standard contractual clauses. We do not sell your details or use them for advertising.': (
        'Sivusto ja sen lomake toimivat Cloudflaren palvelussa, ja sähköpostimme on Zonerilla Suomessa. Ne käsittelevät tietoja puolestamme. Cloudflare voi käsitellä tietoja EU:n ulkopuolella EU:n vakiosopimuslausekkeiden mukaisesti. Emme myy tietojasi emmekä käytä niitä mainontaan.',
        'ウェブサイトとフォームはCloudflare上で動作し、メールはフィンランドのZonerが運用しています。両社は当社に代わってデータを処理します。CloudflareはEU標準契約条項に基づき、EU域外でデータを処理する場合があります。お客様の情報を販売したり、広告に利用したりすることはありません。',
        '网站及表单运行于 Cloudflare，我们的电子邮件由芬兰的 Zoner 托管。它们代表我们处理数据。Cloudflare 可能依据欧盟标准合同条款在欧盟境外处理数据。我们不会出售您的信息，也不会将其用于广告。',
        '웹사이트와 양식은 Cloudflare에서 운영되고, 이메일은 핀란드의 Zoner가 호스팅합니다. 두 업체는 저희를 대신해 데이터를 처리합니다. Cloudflare는 EU 표준계약조항에 따라 EU 밖에서 데이터를 처리할 수 있습니다. 귀하의 정보를 판매하거나 광고에 사용하지 않습니다.',
        'يعمل الموقع ونموذجه على Cloudflare، ويستضيف بريدنا الإلكتروني مزوّد Zoner في فنلندا. وهما يعالجان البيانات نيابة عنا. وقد تعالج Cloudflare البيانات خارج الاتحاد الأوروبي وفق البنود التعاقدية القياسية للاتحاد. لا نبيع بياناتكم ولا نستخدمها للإعلانات.'),
    'Cookies and analytics': ('Evästeet ja analytiikka', 'Cookieとアクセス解析', 'Cookie 与分析', '쿠키와 분석', 'ملفات تعريف الارتباط والتحليلات'),
    'This website sets no cookies and uses no advertising trackers.': (
        'Tämä sivusto ei aseta evästeitä eikä käytä mainosseurantaa.', '本ウェブサイトはCookieを設定せず、広告用の追跡も行いません。', '本网站不设置 Cookie，也不使用广告跟踪。', '이 웹사이트는 쿠키를 설정하지 않으며 광고 추적기도 사용하지 않습니다.', 'لا يضع هذا الموقع أي ملفات تعريف ارتباط ولا يستخدم أدوات تتبّع إعلانية.'),
    'Your rights': ('Oikeutesi', 'お客様の権利', '您的权利', '귀하의 권리', 'حقوقكم'),
    'You can ask us for a copy of your data, ask us to correct or delete it, or object to its use, by writing to the address above. You may also complain to the Office of the Data Protection Ombudsman in Finland (tietosuoja.fi).': (
        'Voit pyytää kopion tiedoistasi, pyytää niiden korjaamista tai poistamista tai vastustaa niiden käyttöä kirjoittamalla yllä olevaan osoitteeseen. Voit myös tehdä valituksen tietosuojavaltuutetun toimistolle (tietosuoja.fi).',
        '上記の宛先にご連絡いただければ、データの写しの請求、訂正や削除の依頼、利用への異議申し立てができます。また、フィンランドのデータ保護オンブズマン事務所（tietosuoja.fi）に苦情を申し立てることもできます。',
        '您可以写信至上述地址，索取您的数据副本，要求更正或删除，或反对其使用。您也可以向芬兰数据保护监察专员办公室（tietosuoja.fi）投诉。',
        '위 주소로 연락하시면 데이터 사본을 요청하거나, 정정 또는 삭제를 요청하거나, 이용에 반대하실 수 있습니다. 핀란드 개인정보보호 옴부즈만 사무소(tietosuoja.fi)에 민원을 제기하실 수도 있습니다.',
        'يمكنكم طلب نسخة من بياناتكم أو تصحيحها أو حذفها أو الاعتراض على استخدامها بمراسلتنا على العنوان أعلاه. ويمكنكم أيضًا تقديم شكوى إلى مكتب أمين المظالم لحماية البيانات في فنلندا (tietosuoja.fi).'),
}
