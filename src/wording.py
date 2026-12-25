# Our own photo tool averages the colours in the middle of the picture. It is not AI, so our pages no longer say it is.
# Articles that discuss AI diagnosis tools in general are left alone.
HOME={
'en':[('using our AI camera and visual quiz','with a visual quiz and a photo color check',2),('using visual quiz and AI smart camera','with a visual quiz and a photo color check',2),('How does the AI camera work?','How does the photo check work?',2),('📸 AI Smart Analysis (Beta)','Photo color check (beta)',1),('⏳ AI Analyzing Skin Tone...','Reading the colors in your photo...',1),('zone">AI<','zone">Photo<',1)],
'ko':[('AI 사진 분석으로','사진 색 확인으로',4),('AI 카메라 분석은 어떻게 작동하나요?','사진 색 확인은 어떻게 작동하나요?',2),('zone">AI 분석<','zone">사진 색 확인<',1),('📸 AI 스마트 분석 및 진단 (Beta)','사진 색 확인 (베타)',1),('📸 사진 촬영 및 AI 분석하기','사진 찍고 색 확인하기',1),('⏳ AI가 실시간 피부 톤 분석 중...','사진의 색을 읽는 중...',1)],
'ja':[('AI写真分析で','写真のカラーチェックで',2),('AIカメラ分析で','写真のカラーチェックで',2),('AIカメラ分析はどのように機能しますか？','写真のカラーチェックはどのような仕組みですか？',2),('zone">AI<','zone">写真<',1),('📸 AIスマート分析 (Beta)','写真のカラーチェック（ベータ版）',1),('📸 撮影してAI分析する','撮影して色を確認する',1),('⏳ AIが肌トーンをリアルタイム分析中...','写真の色を読み取っています...',1)],
'es':[('usando nuestra cámara IA y un quiz visual','con un quiz visual y una prueba de color por foto',2),('con quiz visual y cámara inteligente con IA','con un quiz visual y una prueba de color por foto',2),('¿Cómo funciona el análisis con cámara de IA?','¿Cómo funciona la prueba de color por foto?',2),('zone">AI<','zone">Foto<',1),('📸 Análisis Inteligente con IA (Beta)','Prueba de color por foto (beta)',1),('⏳ La IA está analizando tu tono de piel...','Leyendo los colores de tu foto...',1)],
'de':[('Finde mit unserer KI-Kamera und dem visuellen Quiz heraus','Finde mit einem visuellen Quiz und einem Foto-Farbcheck heraus',2),('mit visuellem Quiz und smarter KI-Kamera','mit visuellem Quiz und Foto-Farbcheck',2),('Wie funktioniert die KI-Kamera-Analyse?','Wie funktioniert der Foto-Farbcheck?',2),('zone">AI<','zone">Foto<',1),('📸 Smarte KI-Analyse (Beta)','Foto-Farbcheck (Beta)',1),('⏳ KI analysiert deinen Hautton...','Die Farben in deinem Foto werden gelesen...',1),('Sie berechnet die RGB','Er berechnet die RGB',2)],
'pt':[('com nossa câmera de IA e questionário visual','com um questionário visual e um teste de cor por foto',2),('com questionário visual e câmera inteligente de IA','com questionário visual e teste de cor por foto',2),('Como funciona a análise por câmera com IA?','Como funciona o teste de cor por foto?',2),('zone">AI<','zone">Foto<',1),('📸 Análise Inteligente com IA (Beta)','Teste de cor por foto (beta)',1),('⏳ A IA está analisando seu tom de pele...','Lendo as cores da sua foto...',1),('Ela calcula os valores','Ele calcula os valores',2)],
'zh':[('AI拍照分析','照片色彩检测',2),('AI智能拍照分析','照片色彩检测',2),('AI摄像头分析是如何工作的？','照片色彩检测是如何工作的？',2),('zone">AI<','zone">照片<',1),('📸 AI智能分析诊断 (Beta)','照片色彩检测（测试版）',1),('📸 拍照并进行AI分析','拍照检测色彩',1),('⏳ AI正在实时分析肤色中...','正在读取照片中的颜色...',1)]}
CTA={'en':('4 questions and AI photo analysis','4 questions and a photo color check'),'ko':('4가지 질문과 AI 사진 분석으로','4가지 질문과 사진 색 확인으로'),'ja':('AI写真分析で','写真のカラーチェックで'),'es':('an&aacute;lisis de foto con IA','una prueba de color por foto'),'de':('KI-Fotoanalyse','Foto-Farbcheck'),'pt':('análise de foto com IA','um teste de cor por foto'),'zh':('AI照片分析','照片色彩检测')}
import glob,re
n=0
for l,rs in HOME.items():
    s=rd(f'{l}/index.html')
    for a,b,c in rs:
        assert s.count(a)==c,(l,a,s.count(a),c); s=s.replace(a,b)
    left=re.findall(r'.{0,30}(?<![A-Za-z])(?:AI|KI|IA)(?![A-Za-z]).{0,30}',s); print(l,'left',left); wr(f'{l}/index.html',s)
    a,b=CTA[l]
    for f in glob.glob(f'{P}/{l}/**/*.html',recursive=True):
        t=open(f,encoding='utf-8').read(); m=re.search(r'class="cta-card">.*?</a>',t,re.S)
        if m and a in m.group(0): open(f,'w',encoding='utf-8').write(t[:m.start()]+m.group(0).replace(a,b)+t[m.end():]); n+=1
print('cta pages',n)
