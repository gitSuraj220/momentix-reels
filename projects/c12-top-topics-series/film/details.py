S=[
('MATHS','Maths','maths',60,80,'65/1/1','topics',10,'SHEET','formula sheet','https://youtu.be/yfBY9uqAC2E','Class 12 Maths Important Questions 2027: 7 Most Repeated Questions',
 'Class 12 Maths Most Important Topics for Board Exam 2027: 10 Topics = 60 Marks',
 [('Integrals',11),('Probability',8),('3D Geometry',7),('Application of Derivatives',7),('Matrix se equations',5),('Differential Equations',5),('Relations and Functions',5),('Integration se Area',5),('Linear Programming',4),('Inverse Trigonometry',3)],
 'class 12 maths most important topics, class 12 maths important topics 2027, class 12 maths board exam 2027, class 12 maths most important questions, class 12 maths chapter wise weightage, integrals class 12, probability class 12, 3d geometry class 12, application of derivatives class 12, matrices class 12, lpp class 12, cbse class 12 maths, class 12 maths revision',
 'Yes (the first 1.3 seconds use an AI image of an exam hall)'),
('PHYSICS','Physics','physics',57,70,'55/1/1','topics',8,'PHYSICS','formula sheet','https://youtu.be/a_XBfw1-gYE','Class 12 Physics Board Paper 2026 Solutions',
 'Class 12 Physics Most Important Topics for Board Exam 2027: 8 Topics = 57 Marks',
 [('Ray Optics',12),('Electric Field and Gauss Law',11),('Semiconductors',7),('Photoelectric Effect',7),('Galvanometer',6),('EMI and Transformer',5),('Capacitor',5),('Wave Optics',4)],
 'class 12 physics most important topics, class 12 physics important topics 2027, class 12 physics board exam 2027, class 12 physics important derivations, class 12 physics chapter wise weightage, ray optics class 12, gauss law class 12, semiconductor class 12, photoelectric effect class 12, capacitor class 12, wave optics class 12, cbse class 12 physics',
 'No (animation made in code)'),
('CHEMISTRY','Chemistry','chemistry',52,70,'56/1/1','chapters',7,'CHEMISTRY','reactions sheet','https://youtu.be/LcH77kdzBQk','Class 12 Chemistry Board Paper 2026 Solutions',
 'Class 12 Chemistry Most Important Chapters for Board Exam 2027: 7 Chapters = 52 Marks',
 [('Electrochemistry',9),('Aldehydes and Ketones',8),('Biomolecules',7),('Coordination Compounds',7),('d and f Block',7),('Chemical Kinetics',7),('Solutions',7)],
 'class 12 chemistry most important chapters, class 12 chemistry important topics 2027, class 12 chemistry board exam 2027, class 12 chemistry chapter wise weightage, electrochemistry class 12, nernst equation, aldehydes ketones class 12, coordination compounds class 12, d and f block class 12, chemical kinetics class 12, biomolecules class 12, cbse class 12 chemistry',
 'No (animation made in code)'),
('BIOLOGY','Biology','biology',59,70,'57/1/1','topics',7,'BIOLOGY','diagram sheet','','',
 'Class 12 Biology Most Important Topics for Board Exam 2027: 7 Topics = 59 Marks',
 [('Biotechnology',12),('Health and Disease',11),('Genetics',10),('Plant Reproduction',9),('Human Reproduction',7),('DNA',5),('Evolution',5)],
 'class 12 biology most important topics, class 12 biology important topics 2027, class 12 biology board exam 2027, class 12 biology important diagrams, class 12 biology chapter wise weightage, biotechnology class 12, genetics class 12, human reproduction class 12, human health and disease class 12, dna class 12, evolution class 12, cbse class 12 biology',
 'No (animation made in code)')]
o=['CLASS 12 TOP TOPICS SERIES: UPLOAD DETAILS','Order: Maths, Physics, Chemistry, Biology. One reel every 2 days.','Set the Instagram auto-DM BEFORE each reel goes live, because the video promises a free sheet.','']
for (U,N,p,m,tot,st,w,n,kw,sh,rel,rt,ti,L,tags,ai) in S:
    assert sum(x for _,x in L)==m and len(L)==n and len(ti)<=100 and len(tags)<=500,(U,sum(x for _,x in L),len(ti),len(tags))
    li='\n'.join(f'{i+1}. {a}: {b} marks' for i,(a,b) in enumerate(L))
    o+=['='*60,U,'='*60,f'YouTube file: C12_{N}_Top_Topics_YouTube.mp4',f'Instagram/Facebook file: C12_{N}_Top_Topics_Instagram.mp4',f'Cover: C12_{N}_Cover.jpg','','YOUTUBE TITLE',ti,'','YOUTUBE DESCRIPTION',
    f'Class 12 {N} ke 2026 CBSE paper (Set {st}) mein {tot} mein se {m} marks in {n} {w} se aaye:','',li,'',f'Ye ek saal ke ek set ka analysis hai, prediction nahi. Baaki chapters bhi padho.','',f'Class 12 {N} notes: https://momentixstudy.com/class12/{p}']+([f'Full video: {rel}'] if rel else [])+['',f'#class12{p} #boardexam2027 #cbse','','YOUTUBE TAGS',tags,'','RELATED VIDEO',f'{rt} ({rel})' if rel else 'None yet: there is no Class 12 Biology long video on the channel. The video ends with a comment question instead.','','PLAYLIST: Class 12  |  AUDIENCE: Not made for kids  |  CATEGORY: Education',f'ALTERED/AI CONTENT: {ai}','','INSTAGRAM + FACEBOOK CAPTION',
    f'Class 12 {N} most important {w} for boards 🎯',f'2026 ke paper mein {tot} mein se {m} marks sirf in {n} {w} se.','',li,'',f'Free {sh} chahiye? Comment karo "{kw}" 👇','','Save kar lo, revision mein kaam aayega.','(CBSE 2026, ek set ka analysis. Prediction nahi hai.)','',f'#class12 #class12{p} #cbseboard #boardexam2027 #class12boards','',f'AUTO-DM KEYWORD: {kw}  |  FILE TO SEND: C12_{N}_Free_Sheet.pdf','']
open('final/Upload_Details.txt','w').write('\n'.join(o)); print(open('final/Upload_Details.txt').read()[:2600])
