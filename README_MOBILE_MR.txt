LIVE TRAIN TRACKER — iPHONE ONLY SETUP (मराठी)

महत्त्वाचे:
- iPhone वर हा Python backend थेट चालवायचा नाही. तो मोफत cloud hosting वर चालेल.
- iPhone वर Safari मधून वेबसाइट उघडून Home Screen वर App सारखी add करायची.
- API key फक्त Render च्या Environment Variables मध्ये टाकायची. HTML/GitHub मध्ये कधीही टाकू नका.

भाग 1 — RailRadar API Key
1. Safari मध्ये https://railradar.in/docs/quickstart उघडा.
2. Google किंवा Email ने account तयार करा.
3. Dashboard मध्ये mobile number activate करून rg_ ने सुरू होणारी API key घ्या.
4. ही key कोणालाही पाठवू नका.
5. Free plan ची quota dashboard मध्ये तपासा. Docs नुसार 500 requests/month आणि 30 requests/minute; quota बदलू शकते.

भाग 2 — GitHub वर कोड ठेवणे (iPhone Safari)
1. https://github.com उघडा आणि sign in करा / account तयार करा.
2. + > New repository निवडा.
3. Repository नाव: live-train-tracker
4. Public निवडणे सोपे; Create repository करा.
5. Repository मध्ये Add file > Upload files निवडा.
6. iPhone Files app मधून या ZIP मधील सर्व फाइल्स निवडा आणि upload/commit करा.
   आवश्यक फाइल्स: index.html, server.py, render.yaml, requirements.txt,
   manifest.webmanifest, sw.js, apple-touch-icon.png.
   README_MOBILE_MR.txt ऐच्छिक आहे.

भाग 3 — Render वर मोफत Backend Deploy
1. https://render.com उघडा आणि GitHub ने sign up/sign in करा.
2. New > Blueprint निवडा.
3. GitHub repository 'live-train-tracker' connect करा.
4. Render ला render.yaml सापडेल. Apply निवडा.
5. Environment variable RAILRADAR_API_KEY मागितल्यावर तुझी rg_ key paste करा.
6. Deploy पूर्ण होईपर्यंत थांबा. Render कडून https://...onrender.com असा URL मिळेल.
7. तो URL Safari मध्ये उघडा. API connection status दिसेल.

भाग 4 — iPhone वर App सारखे Install
1. Safari मध्ये Render URL उघडा (Chrome नव्हे; iPhone वर Add to Home Screen साठी Safari वापरा).
2. Share बटण (चौकोनातून वर बाण) दाबा.
3. Add to Home Screen निवडा.
4. नाव 'Train Tracker' ठेवा आणि Add दाबा.
5. आता Home Screen वरील icon मधून उघडा.

वापर:
- ट्रेन नंबर निवडा किंवा टाइप करा आणि Check live status दाबा.
- Auto-refresh default बंद ठेवा; quota वाचवण्यासाठी गरज असेल तेव्हाच वापरा.
- Render Free service 15 मिनिटे वापर नसेल तर sleep होते; पहिल्या request ला पुन्हा सुरू होण्यासाठी साधारण एक मिनिट लागू शकतो.

मर्यादा:
- RailRadar ही स्वतंत्र third-party सेवा आहे; Indian Railways/IRCTC ची अधिकृत सेवा नाही.
- सर्व Mumbai local/MEMU train numbers साठी live GPS डेटा मिळेलच असे नाही.
- Live tracking API ने ट्रेन/डेटा न दिल्यास timetable countdown चालेल, पण प्रत्यक्ष location दिसणार नाही.
- Render Free hosting कायम online असण्याची हमी देत नाही.
