import React, { useState, useEffect, useRef } from 'react';
import { Link } from 'react-router';
import { WhatsAppCommunityCard } from '../components/WhatsAppCommunityCard';

// ── 6 आधिकारिक RTECHLAB विषय (सटीक क्रम एवं वास्तविक पेज संख्या) ────────
const SUBJECTS_HI = [
  {
    id: 'server2025',
    title: 'माइक्रोसॉफ्ट विंडोज सर्वर 2025 एवं एक्टिव डायरेक्टरी प्रशासन',
    subtitle: 'AD DS, GPO, DNS, DHCP, हॉटपैचिंग, 32KB AD DB और हाइब्रिड क्लाउड एडमिनिस्ट्रेशन',
    desc: 'जीरो से प्रोडक्शन एंटरप्राइज प्रशासन: क्लाइंट-सर्वर आर्किटेक्चर, एक्टिव डायरेक्टरी (AD DS), ग्रुप पॉलिसी (GPO), एंटरप्राइज DNS व DHCP, IIS वेब सर्वर, FSRM रैंसमवेयर प्रोटेक्शन, सर्वर 2025 फ्लैगशिप हॉटपैचिंग व SMB over QUIC, टॉप 50 MNC सिसएडमिन इंटरव्यू वॉल्ट एवं ₹18 LPA करियर ब्लूप्रिंट।',
    pages: '60 पेजेस मास्टर गाइड',
    bundlePages: '140 पेजेस सम्पूर्ण करियर सूट',
    tag: 'एंटरप्राइज फ्लैगशिप · एडिशन 1 (2027)',
    accent: 'sky',
    badge: '🔥 2027 फ्लैगशिप',
    badgeSub: 'क्लाउड व सिसएडमिन ट्रैक (₹3.5L–₹18L+)',
    previewPdfEn: '/downloads/Windows-Server-2025-English-Edition-1-5Page-Preview.pdf',
    previewPdfHi: '/downloads/Windows-Server-2025-Hindi-Edition-1-5Page-Preview.pdf',
    previewPdfGu: '/downloads/Windows-Server-2025-Gujarati-Edition-1-5Page-Preview.pdf',
    fullPdfEn: '/downloads/Windows-Server-2025-English-Master-Guide.pdf',
    fullPdfHi: '/downloads/Windows-Server-2025-Hindi-Master-Guide.pdf',
    fullPdfGu: '/downloads/Windows-Server-2025-Gujarati-Master-Guide.pdf',
    bundleZip: '/downloads/Windows-Server-2025-Career-Accelerator-Bundle.zip',
    bundleZipSize: '17.3 MB',
    bundleItems: [
      { name: 'विंडोज सर्वर 2025 कोर मास्टर गाइड (हिंदी)', pages: '60 पेजेस', file: 'Windows-Server-2025-Hindi-Master-Guide.pdf', badge: 'मुख्य हिंदी गाइड' },
      { name: 'विंडोज सर्वर 2025 कोर मास्टर गाइड (English)', pages: '60 पेजेस', file: 'Windows-Server-2025-English-Master-Guide.pdf', badge: 'English Edition' },
      { name: 'विंडोज सर्वर 2025 कोर मास्टर गाइड (ગુજરાતી)', pages: '60 पेजेस', file: 'Windows-Server-2025-Gujarati-Master-Guide.pdf', badge: 'ગુજરાતી આવૃત્તિ' },
      { name: 'टॉप 50 MNC सिस्टम्स एडमिनिस्ट्रेटर इंटरव्यू वॉल्ट', pages: '10 पेजेस', file: 'Windows-Server-2025-Top-50-MNC-Interview-Vault.pdf', badge: 'इंटरव्यू वॉल्ट' },
      { name: '12 हैंड्स-ऑन एंटरप्राइज लैब्स व पॉवरशेल वर्कबुक', pages: '7 पेजेस', file: 'Windows-Server-2025-Practice-Set-and-Lab-Workbook.pdf', badge: 'लैब वर्कबुक' },
      { name: 'सिसएडमिन से क्लाउड आर्किटेक्ट करियर व सैलरी ब्लूप्रिंट', pages: '3 पेजेस', file: 'Windows-Server-2025-System-Admin-Career-and-Salary-Blueprint.pdf', badge: 'सैलरी ब्लूप्रिंट' },
      { name: '1-क्लिक मास्टर ZIP ऑफलाइन बंडल', pages: 'सभी 6 डिलीवरेबल्स', file: 'Windows-Server-2025-Career-Accelerator-Bundle.zip', badge: '1-Click ZIP' },
    ],
    topics: [
      'अध्याय 01-03: सर्वर आर्किटेक्चर, हार्डवेयर साइजिंग, वर्चुअलाइजेशन व सर्वर 2025 इंस्टॉलेशन',
      'अध्याय 04-06: एक्टिव डायरेक्टरी (AD DS), फॉरेस्ट/डोमेन टोपोलॉजी, 5 FSMO रोल्स व डोमेन जॉइन',
      'अध्याय 07-08: ग्रुप पॉलिसी (GPO) आर्किटेक्चर, USB लॉकडाउन व एंटरप्राइज DNS/DHCP',
      'अध्याय 09-11: फाइल सर्विसेज व FSRM रैंसमवेयर प्रोटेक्शन, IIS 10.x SSL सर्वर व Hyper-V',
      'अध्याय 12-14: सर्वर 2025 हॉटपैचिंग, SMB over QUIC, डिजास्टर रिकवरी, बैकअप व करियर रोडमैप',
    ],
  },
  {
    id: 'ai',
    title: 'आर्टिफिशियल इंटेलिजेंस (AI) मास्टर गाइड',
    subtitle: 'डीप लर्निंग, न्यूरल नेटवर्क्स, LLMs, प्रॉम्प्ट इंजीनियरिंग व ऑटोनॉमस एजेंट्स',
    desc: 'मशीन लर्निंग, ट्रांसफॉर्मर आर्किटेक्चर, अटेंशन मैकेनिज्म, एंटरप्राइज प्रॉम्प्ट इंजीनियरिंग, RAG वेक्टर सर्च, ऑटोनॉमस AI एजेंट्स और 2027 भारत व ग्लोबल IT जॉब मार्केट का संपूर्ण रोडमैप।',
    pages: '44 पेजेस मास्टर गाइड',
    bundlePages: '112 पेजेस सम्पूर्ण करियर सूट',
    tag: '2027 नेक्स्ट-जेन एडिशन · एडिशन 1',
    accent: 'purple',
    badge: '🔥 सबसे ज्यादा लोकप्रिय',
    badgeSub: 'हाई CTC करियर ट्रैक (₹6L–₹22L+)',
    previewPdfEn: '/downloads/AI-Essentials-English-Edition-1-5Page-Preview.pdf',
    previewPdfHi: '/downloads/AI-Essentials-Hindi-Edition-1-5Page-Preview.pdf',
    previewPdfGu: '/downloads/AI-Essentials-Gujarati-Edition-1-5Page-Preview.pdf',
    fullPdfEn: '/downloads/AI-Essentials-English-Edition-1.pdf',
    fullPdfHi: '/downloads/AI-Essentials-Hindi-Edition-1.pdf',
    fullPdfGu: '/downloads/AI-Essentials-Gujarati-Edition-1.pdf',
    bundleZip: '/downloads/AI-Career-Accelerator-Bundle.zip',
    bundleZipSize: '6.4 MB',
    bundleItems: [
      { name: 'AI एसेंशियल्स कोर मास्टर गाइड (हिंदी)', pages: '44 पेजेस', file: 'AI-Essentials-Hindi-Edition-1.pdf', badge: 'मुख्य हिंदी गाइड' },
      { name: 'AI एसेंशियल्स कोर मास्टर गाइड (अंग्रेज़ी)', pages: '44 पेजेस', file: 'AI-Essentials-English-Edition-1.pdf', badge: 'English Edition' },
      { name: 'शीर्ष 50 AI इंटरव्यू प्रश्न व 100 एंटरप्राइज प्रॉम्प्ट्स वॉल्ट', pages: '12 पेजेस', file: 'AI-Top-50-Interview-Questions-and-100-Enterprise-Prompts-Vault.pdf', badge: 'इंटरव्यू वॉल्ट' },
      { name: 'AI करियर, सैलरी ब्लूप्रिंट व रोडमैप', pages: '12 पेजेस', file: 'AI-Career-and-Salary-Blueprint-Edition-1.pdf', badge: 'सैलरी ब्लूप्रिंट' },
      { name: '1-क्लिक मास्टर ZIP ऑफलाइन बंडल', pages: 'सभी 4 PDFs', file: 'AI-Career-Accelerator-Bundle.zip', badge: '1-Click ZIP' },
    ],
    topics: [
      'अध्याय 01-02: AI का इतिहास, मशीन लर्निंग बेसिक्स और डीप न्यूरल नेटवर्क्स',
      'अध्याय 03-04: ट्रांसफॉर्मर आर्किटेक्चर, सेल्फ-अटेंशन और LLM इंटरनल्स',
      'अध्याय 05-06: एंटरप्राइज प्रॉम्प्ट इंजीनियरिंग और RAG वेक्टर सर्च पाइपलाइन',
      'अध्याय 07-08: ऑटोनॉमस AI एजेंट्स, टूल कॉलिंग और मल्टी-एजेंट सिस्टम्स',
      'अध्याय 09-10: एथिकल AI, भारत vs ग्लोबल IT जॉब मार्केट और 2027 करियर ब्लूप्रिंट',
    ],
  },
  {
    id: 'office-365',
    title: 'माइक्रोसॉफ्ट ऑफिस 365 एंटरप्राइज सूट',
    subtitle: 'एडवांस्ड एक्सेल, वर्ड, पॉवरपॉइंट, एक्सेस, आउटलुक और MIS ऑटोमेशन',
    desc: 'कॉर्पोरेट वर्ड लीगल ड्राफ्टिंग, एडवांस्ड एक्सेल XLOOKUP, पावर क्वेरी, पिवट टेबल्स, एग्जीक्यूटिव पॉवरपॉइंट पिच डेक्स, एक्सेस रिलेशनल डेटाबेस और MIS वर्कफ़्लो।',
    pages: '113 पेजेस मास्टर गाइड',
    bundlePages: '272 पेजेस सम्पूर्ण करियर सूट',
    tag: 'कॉर्पोरेट MIS स्टैंडर्ड · एडिशन 1',
    accent: 'blue',
    badge: '⚡ 100% जॉब रेडी',
    badgeSub: 'कॉर्पोरेट MIS स्टैंडर्ड (₹3.5L–₹9.5L)',
    previewPdfEn: '/downloads/Office-365-English-Edition-1-5Page-Preview.pdf',
    previewPdfHi: '/downloads/Office-365-Hindi-Edition-1-5Page-Preview.pdf',
    previewPdfGu: '/downloads/Office-365-Gujarati-Edition-1-5Page-Preview.pdf',
    fullPdfEn: '/downloads/Office-365-English-Edition-1.pdf',
    fullPdfHi: '/downloads/Office-365-Hindi-Edition-1.pdf',
    fullPdfGu: '/downloads/Office-365-Gujarati-Edition-1.pdf',
    bundleZip: '/downloads/Office-365-Career-Accelerator-Bundle.zip',
    bundleZipSize: '68.3 MB',
    bundleItems: [
      { name: '🎁 फ्री बोनस: ऑफिस 365 22-पेज कम्प्लीट डेस्क एडिशन (EN/HI/GU)', pages: '22 पेजेस × 3 भाषाएँ', file: 'Office-365-22Page-Minimalist-Hindi.pdf', badge: '₹22 FREE BONUS' },
      { name: 'ऑफिस 365 एंटरप्राइज मास्टर गाइड (हिंदी)', pages: '113 पेजेस', file: 'Office-365-Hindi-Edition-1.pdf', badge: 'मुख्य हिंदी गाइड' },
      { name: 'ऑफिस 365 एंटरप्राइज मास्टर गाइड (अंग्रेज़ी)', pages: '113 पेजेस', file: 'Office-365-English-Edition-1.pdf', badge: 'English Edition' },
      { name: 'ऑफिस 365 एंटरप्राइज मास्टर गाइड (ગુજરાતી)', pages: '113 पेजेस', file: 'Office-365-Gujarati-Edition-1.pdf', badge: 'ગુજરાતી આવૃત્તિ' },
      { name: 'शीर्ष 100 शॉर्टकट्स व 50 MIS इंटरव्यू वॉल्ट (हिंदी)', pages: '9 पेजेस', file: 'Office-365-Top-100-Shortcuts-and-50-MIS-Interview-Vault-Hindi.pdf', badge: 'हिंदी वॉल्ट' },
      { name: 'शीर्ष 100 शॉर्टकट्स व 50 MIS इंटरव्यू वॉल्ट (अंग्रेज़ी)', pages: '9 पेजेस', file: 'Office-365-Top-100-Shortcuts-and-50-MIS-Interview-Vault-English.pdf', badge: 'English Vault' },
      { name: 'प्रैक्टिकल एक्सेल टेम्पलेट्स व फॉर्मूला वर्कबुक', pages: '16 पेजेस', file: 'Office-365-Practical-Excel-Templates-Workbook-Guide.pdf', badge: 'प्रैक्टिकल लैब्स' },
      { name: 'वर्ड व एक्सेल हैंड्स-ऑन प्रैक्टिस टेम्पलेट्स (.docx व .xlsx)', pages: '6 रेडी फाइल्स', file: 'Office-365-Practice-Templates-and-Lab-Files.zip', badge: 'हैंड्स-ऑन फाइल्स' },
      { name: 'MIS एग्जीक्यूटिव करियर, सैलरी ब्लूप्रिंट व रोडमैप', pages: '12 पेजेस', file: 'Office-365-MIS-Career-and-Salary-Blueprint-Edition-1.pdf', badge: 'सैलरी ब्लूप्रिंट' },
      { name: '1-क्लिक मास्टर ZIP ऑफलाइन बंडल', pages: 'सभी PDFs + लैब फाइल्स', file: 'Office-365-Career-Accelerator-Bundle.zip', badge: '1-Click ZIP' },
    ],
    topics: [
      'अध्याय 01-03: वर्ड 365 कॉर्पोरेट आर्किटेक्चर, मेल मर्ज व लीगल ड्राफ्टिंग',
      'अध्याय 04-07: एडवांस्ड एक्सेल XLOOKUP, पिवट टेबल्स, पावर क्वेरी व डायनामिक ऐरे',
      'अध्याय 08-09: एग्जीक्यूटिव पॉवरपॉइंट पिच डेक्स, डेटा स्टोरीटेलिंग व मास्टर स्लाइड्स',
      'अध्याय 10-12: एक्सेस रिलेशनल डेटाबेस, आउटलुक इनबॉक्स जीरो व सुरक्षा नियम',
      'अध्याय 13: टॉप 100 कॉर्पोरेट शॉर्टकट्स व 50 MIS इंटरव्यू क्वेश्चन बैंक',
    ],
  },
  {
    id: 'fundamentals',
    title: 'कम्प्यूटर फंडामेंटल्स व सिलिकॉन आर्किटेक्चर',
    subtitle: 'IPO साइकिल, मेमोरी हायरार्की, ऑपरेटिंग सिस्टम व हार्डवेयर डायग्नोस्टिक्स',
    desc: 'सिलिकॉन IPO साइकिल, RAM/ROM स्टोरेज हायरार्की, CPU मशीन साइकिल, OS कर्नेल आर्किटेक्चर, PC असेंबली और टॉप 50 MNC प्लेसमेंट इंटरव्यू प्रश्न।',
    pages: '45 पेजेस मास्टर गाइड',
    bundlePages: '119 पेजेस सम्पूर्ण करियर सूट',
    tag: 'कोर फाउंडेशन · एडिशन 1',
    accent: 'emerald',
    badge: '💻 कोर फाउंडेशन',
    badgeSub: 'सिलिकॉन आर्किटेक्चर (₹3.2L–₹7.5L)',
    previewPdfEn: '/downloads/Computer-Fundamentals-English-Edition-1-5Page-Preview.pdf',
    previewPdfHi: '/downloads/Computer-Fundamentals-Hindi-Edition-1-5Page-Preview.pdf',
    previewPdfGu: '/downloads/Computer-Fundamentals-Gujarati-Edition-1-5Page-Preview.pdf',
    fullPdfEn: '/downloads/Computer-Fundamentals-English-Edition-1.pdf',
    fullPdfHi: '/downloads/Computer-Fundamentals-Hindi-Edition-1.pdf',
    fullPdfGu: '/downloads/Computer-Fundamentals-Gujarati-Edition-1.pdf',
    bundleZip: '/downloads/RTechLab-Computer-Fundamentals-Premium-Suite-Edition-1.zip',
    bundleZipSize: '30 MB',
    bundleItems: [
      { name: 'कम्प्यूटर फंडामेंटल्स कोर मास्टर गाइड (हिंदी)', pages: '45 पेजेस', file: 'Computer-Fundamentals-Hindi-Edition-1.pdf', badge: 'मुख्य हिंदी गाइड' },
      { name: 'कम्प्यूटर फंडामेंटल्स कोर मास्टर गाइड (अंग्रेज़ी)', pages: '45 पेजेस', file: 'Computer-Fundamentals-English-Edition-1.pdf', badge: 'English Edition' },
      { name: 'एंटरप्राइज व FAANG सिस्टम्स डीप-डाइव', pages: '7 पेजेस', file: 'Computer-Fundamentals-Enterprise-DeepDive-Edition-1.pdf', badge: 'FAANG डीप-डाइव' },
      { name: 'शीर्ष 50 MNC प्लेसमेंट इंटरव्यू प्रैक्टिस वॉल्ट', pages: '7 पेजेस', file: 'Computer-Fundamentals-Interview-Practice-Vault-Edition-1.pdf', badge: 'इंटरव्यू वॉल्ट' },
      { name: 'करियर व सैलरी ब्लूप्रिंट रोडमैप', pages: '5 पेजेस', file: 'Computer-Fundamentals-Career-Salary-Blueprint-Edition-1.pdf', badge: 'सैलरी ब्लूप्रिंट' },
      { name: 'प्रैक्टिकल लैब डायग्नोस्टिक्स वर्कबुक', pages: '10 पेजेस', file: 'Computer-Fundamentals-Practical-Lab-Workbook-Edition-1.pdf', badge: 'प्रैक्टिकल लैब्स' },
      { name: '1-क्लिक मास्टर ZIP ऑफलाइन बंडल', pages: 'सभी 6 PDFs', file: 'RTechLab-Computer-Fundamentals-Premium-Suite-Edition-1.zip', badge: '1-Click ZIP' },
    ],
    topics: [
      'अध्याय 01-02: सिलिकॉन IPO साइकिल, आधुनिक I/O पोर्ट्स व 5 पीढ़ियाँ',
      'अध्याय 03-05: RAM/ROM हायरार्की, L1-L3 कैश, CPU मशीन साइकिल व लॉजिक गेट्स',
      'अध्याय 06-08: OS आर्किटेक्चर, कर्नेल, मेमोरी मैनेजमेंट व सुरक्षा',
      'अध्याय 09: कम्प्यूटर असेंबली, ESD सेफ्टी स्टैंडर्ड्स व डायग्नोस्टिक टूल्स',
      'अध्याय 10: टॉप 50 MNC टेक्निकल प्लेसमेंट इंटरव्यू क्वेश्चन बैंक',
    ],
  },
  {
    id: 'tally',
    title: 'टैली प्राइम विद जीएसटी एवं कॉर्पोरेट अकाउंटिंग',
    subtitle: 'सुनहरे नियम, 28 ग्रुप्स, 24 वाउचर्स, आधुनिक जीएसटी (0%/5%/18%) व टीडीएस',
    desc: 'लेखांकन के 3 सुनहरे नियमों से लेकर 28 पूर्व-निर्धारित ग्रुप्स, 24 वाउचर प्रकार, आधुनिक जीएसटी स्लैब्स (0%, 5%, 18%), टीडीएस कटौतियां (धारा 194C, 194J, 194I) और 50+ वास्तविक वाणिज्यिक इनवॉइस सेट्स (ऊंझा मंडी, मोरबी सिरामिक्स, अंतरराज्यीय IGST)।',
    pages: '51 पेजेस मास्टर गाइड',
    bundlePages: '80+ पेजेस सम्पूर्ण करियर सूट',
    tag: 'टैली प्राइम 2027 · एडिशन 1',
    accent: 'amber',
    badge: '📊 गुजरात #1 वोकेशनल ट्रैक',
    badgeSub: 'कॉर्पोरेट अकाउंटेंट ट्रैक (₹2.5L–₹7.5L)',
    previewPdfEn: '/downloads/Tally-Prime-English-Edition-1-5Page-Preview.pdf',
    previewPdfHi: '/downloads/Tally-Prime-Hindi-Edition-1-5Page-Preview.pdf',
    previewPdfGu: '/downloads/Tally-Prime-Gujarati-Edition-1-5Page-Preview.pdf',
    fullPdfEn: '/downloads/Tally-Prime-English-Edition-1.pdf',
    fullPdfHi: '/downloads/Tally-Prime-Hindi-Edition-1.pdf',
    fullPdfGu: '/downloads/Tally-Prime-Gujarati-Edition-1.pdf',
    bundleZip: '/downloads/Tally-Prime-Career-Accelerator-Bundle.zip',
    bundleZipSize: '58.4 MB',
    bundleItems: [
      { name: '🎁 फ्री बोनस: टैली प्राइम 2027 क्विक डेस्क चीट शीट (EN/HI/GU)', pages: '8 पेजेस × 3 भाषाएँ', file: 'Tally-Prime-Quick-Desk-Reference-Cheat-Sheet-Edition-1.pdf', badge: '₹22 FREE BONUS' },
      { name: 'टैली प्राइम विद जीएसटी कोर मास्टर गाइड (हिंदी)', pages: '51 पेजेस', file: 'Tally-Prime-Hindi-Edition-1.pdf', badge: 'मुख्य हिंदी गाइड' },
      { name: 'टैली प्राइम विद जीएसटी कोर मास्टर गाइड (English)', pages: '51 पेजेस', file: 'Tally-Prime-English-Edition-1.pdf', badge: 'English Edition' },
      { name: 'टैली प्राइम विद जीएसटी कोर मास्टर गाइड (ગુજરાતી)', pages: '51 पेजेस', file: 'Tally-Prime-Gujarati-Edition-1.pdf', badge: 'ગુજરાતી આવૃત્તિ' },
      { name: '50-इनवॉइस कमर्शियल प्रैक्टिस वर्कबुक व APMC डेटासेट्स', pages: '16 पेजेस', file: 'Tally-50-Invoice-Commercial-Workbook.pdf', badge: 'प्रैक्टिस वर्कबुक' },
      { name: 'एडवांस्ड टीडीएस व फॉर्म 26Q लाइव प्रैक्टिस सेट', pages: '4 पेजेस', file: 'Tally-TDS-and-Form-26Q-Practice-Workbook.pdf', badge: 'टीडीएस वर्कबुक' },
      { name: 'शीर्ष 50 कॉर्पोरेट अकाउंटेंट व जीएसटी इंटरव्यू वॉल्ट (English)', pages: '6 पेजेस', file: 'Tally-Top-50-Accountant-Interview-Vault.pdf', badge: 'इंटरव्यू वॉल्ट' },
      { name: 'कॉर्पोरेट अकाउंटेंट करियर रोडमैप व सैलरी ब्लूप्रिंट', pages: '2 पेजेस', file: 'Tally-Accountant-Career-Salary-Blueprint-Edition-1.pdf', badge: 'सैलरी ब्लूप्रिंट' },
      { name: '1-क्लिक मास्टर ZIP ऑफलाइन बंडल', pages: 'सभी 10 PDFs', file: 'Tally-Prime-Career-Accelerator-Bundle.zip', badge: '1-Click ZIP' },
    ],
    topics: [
      'अध्याय 01-03: टैली इतिहास (भरत गोयनका), सिस्टम आर्किटेक्चर, 3 सुनहरे नियम व मिस्टर वर्मा 50-एंट्री वर्कफ़्लो',
      'अध्याय 04-06: 28 पूर्व-निर्धारित ग्रुप्स, 24 वाउचर प्रकार व कंपनी निर्माण लैब्स (पालनपुर/अहमदाबाद)',
      'अध्याय 07-08: आधुनिक जीएसटी ढांचा (0%, 5%, 18% स्लैब्स व F11 SOP) व टीडीएस कटौतियां (194C, 194J, 194I)',
      'अध्याय 09-10: 50+ इनवॉइस (ऊंझा जीरा/ईसबगोल, इलेक्ट्रॉनिक्स, अंतरराज्यीय IGST, डेबिट/क्रेडिट नोट्स)',
      'अध्याय 11-12: बैंक समाधान (BRS), CTS-2010 चेक, कॉस्ट सेंटर्स, एवं कैपस्टोन प्रोजेक्ट (सिद्धि विनायक ट्रेडर्स)',
    ],
  },
  {
    id: 'ccna',
    title: 'सिस्को CCNA 200-301 मास्टर सूट',
    subtitle: 'एंटरप्राइज स्विचिंग, OSPF रूटिंग, IPv6 और सिस्को IOS TAC स्टैंडर्ड',
    desc: '3-टियर/स्पाइन-लीफ नेटवर्क आर्किटेक्चर, IPv4 सबनेटिंग VLSM, IPv6 आर्किटेक्चर, सिस्को IOS CLI, VLANs/STP, OSPF और टॉप 120 सिस्को TAC इंटरव्यू प्रश्न।',
    pages: '49 पेजेस मास्टर गाइड',
    bundlePages: '128 पेजेस सम्पूर्ण करियर सूट',
    tag: 'सिस्को TAC स्टैंडर्ड · एडिशन 1',
    accent: 'cyan',
    badge: '🌐 सिस्को TAC स्टैंडर्ड',
    badgeSub: 'नेटवर्क इंजीनियरिंग प्रो (₹4.5L–₹14L+)',
    previewPdfEn: '/downloads/CCNA-200-301-English-Edition-1-5Page-Preview.pdf',
    previewPdfHi: '/downloads/CCNA-200-301-Hindi-Edition-1-5Page-Preview.pdf',
    previewPdfGu: '/downloads/CCNA-200-301-Gujarati-Edition-1-5Page-Preview.pdf',
    fullPdfEn: '/downloads/CCNA-200-301-English-Edition-1.pdf',
    fullPdfHi: '/downloads/CCNA-200-301-Hindi-Edition-1.pdf',
    fullPdfGu: '/downloads/CCNA-200-301-Gujarati-Edition-1.pdf',
    bundleZip: '/downloads/RTechLab-CCNA-200-301-Complete-Career-Bundle-Edition-1.zip',
    bundleZipSize: '19.8 MB',
    bundleItems: [
      { name: 'सिस्को CCNA 200-301 मास्टर गाइड (हिंदी)', pages: '49 पेजेस', file: 'CCNA-200-301-Hindi-Edition-1.pdf', badge: 'मुख्य हिंदी गाइड' },
      { name: 'सिस्को CCNA 200-301 मास्टर गाइड (अंग्रेज़ी)', pages: '49 पेजेस', file: 'CCNA-200-301-English-Edition-1.pdf', badge: 'English Edition' },
      { name: 'सिस्को TAC टॉप 120 टेक्निकल इंटरव्यू वॉल्ट', pages: '14 पेजेस', file: 'CCNA-200-301-Interview-Question-Vault-Edition-1.pdf', badge: 'इंटरव्यू वॉल्ट' },
      { name: 'नेटवर्क इंजीनियर करियर व सैलरी ब्लूप्रिंट', pages: '4 पेजेस', file: 'CCNA-200-301-Network-Engineer-Career-Salary-Blueprint-Edition-1.pdf', badge: 'सैलरी ब्लूप्रिंट' },
      { name: 'पैकेट ट्रेसर हैंड्स-ऑन प्रोडक्शन लैब वर्कबुक', pages: '12 पेजेस', file: 'CCNA-200-301-Packet-Tracer-Lab-Workbook-Edition-1.pdf', badge: 'लैब वर्कबुक' },
      { name: '1-क्लिक मास्टर ZIP ऑफलाइन बंडल', pages: 'सभी 5 PDFs', file: 'RTechLab-CCNA-200-301-Complete-Career-Bundle-Edition-1.zip', badge: '1-Click ZIP' },
    ],
    topics: [
      'अध्याय 01-02: 3-टियर एंटरप्राइज बनाम स्पाइन-लीफ आर्किटेक्चर व केबलिंग',
      'अध्याय 03-04: IPv4 सबनेटिंग मास्टरक्लास (VLSM/FLSM) व IPv6 SLAAC',
      'अध्याय 05-06: सिस्को IOS आर्किटेक्चर, ROMMON रिकवरी व CLI कमांड्स',
      'अध्याय 07-08: स्विचिंग (VLANs/Trunking/STP) व IP रूटिंग (OSPFv2/AD)',
      'अध्याय 09-10: एंटरप्राइज नेटवर्क सर्विसेज (DHCP/NAT/ACL) व TAC वॉल्ट',
    ],
  },
];

const DUAL_22P_CONFIG_HI = {
  tally: { title: 'Tally Prime 2027', folder: 'tally22', tag2: 'p11', label2: 'सैंपल पेज 11 · GST इनवॉइस व E-Way बिल', prefix: 'Tally-Prime' },
  'office-365': { title: 'Microsoft Office 365', folder: 'o365_22', tag2: 'p10', label2: 'सैंपल पेज 10 · Dynamic Arrays (FILTER/SORT)', prefix: 'Office-365' },
  linux: { title: 'Linux & Shell Mastery', folder: 'linux_22', tag2: 'p10', label2: 'सैंपल पेज 10 · awk, sed, cut व Pipes', prefix: 'Linux-Shell-Mastery' },
  hacking: { title: 'Ethical Hacking & Security', folder: 'hacking_22', tag2: 'p10', label2: 'सैंपल पेज 10 · SQL Injection व सुरक्षा', prefix: 'Ethical-Hacking-Security' },
  ccna: { title: 'Cisco CCNA 200-301', folder: 'ccna_22', tag2: 'p6', label2: 'सैंपल पेज 6 · CIDR सबनेटिंग टेबल', prefix: 'Cisco-CCNA-200-301' },
  ai: { title: 'AI Prompt Engineering', folder: 'ai_22', tag2: 'p10', label2: 'सैंपल पेज 10 · Excel व SQL AI प्रॉम्प्ट्स', prefix: 'AI-Prompt-Engineering' },
  python: { title: 'Python & Automation', folder: 'python_22', tag2: 'p10', label2: 'सैंपल पेज 10 · Standard Library टूल्स', prefix: 'Python-Programming-Automation' },
  git: { title: 'Git & GitHub Mastery', folder: 'git_22', tag2: 'p10', label2: 'सैंपल पेज 10 · Merge Conflicts समाधान', prefix: 'Git-GitHub-Mastery' },
};

export function NotesHiPage() {
  const [selectedSubject, setSelectedSubject] = useState(SUBJECTS_HI[0]);
  const [activeSlideIndex, setActiveSlideIndex] = useState(0);
  const [activeStoreTab, setActiveStoreTab] = useState('22'); // '22' | '49' | 'all'
  const [coverPreview, setCoverPreview] = useState(null);
  const [showReelModal, setShowReelModal] = useState(false);
  const [dualStyleModal, setDualStyleModal] = useState(false);
  const [selectedNoteStyle, setSelectedNoteStyle] = useState('minimalist');
  const [selectedNoteLang, setSelectedNoteLang] = useState('hi');
  const carouselRef = useRef(null);
  const [activeSlide22Index, setActiveSlide22Index] = useState(0);
  const carousel22Ref = useRef(null);

  const scrollToSlide22 = (index) => {
    setActiveSlide22Index(index);
    if (carousel22Ref.current) {
      const card = carousel22Ref.current.children[index];
      if (card) {
        card.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
      }
    }
  };

  const handleCarousel22Scroll = (e) => {
    const el = e.currentTarget;
    if (!el || !el.children || el.children.length === 0) return;
    const cardWidth = el.children[0].offsetWidth || 300;
    const scrollLeft = el.scrollLeft;
    const newIndex = Math.min(7, Math.max(0, Math.round(scrollLeft / (cardWidth + 16))));
    if (newIndex !== activeSlide22Index) {
      setActiveSlide22Index(newIndex);
    }
  };
  const [isUpsellOpen, setIsUpsellOpen] = useState(false);
  const [modalSelectedPlan, setModalSelectedPlan] = useState('bundle');

  const scrollToSlide = (index) => {
    setActiveSlideIndex(index);
    if (carouselRef.current) {
      const card = carouselRef.current.children[index];
      if (card) {
        card.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
      }
    }
  };

  const handleCarouselScroll = (e) => {
    const el = e.currentTarget;
    if (!el || !el.children || el.children.length === 0) return;
    const cardWidth = el.children[0].offsetWidth || 300;
    const scrollLeft = el.scrollLeft;
    const newIndex = Math.min(
      SUBJECTS_HI.length - 1,
      Math.max(0, Math.round(scrollLeft / (cardWidth + 16)))
    );
    if (newIndex !== activeSlideIndex) {
      setActiveSlideIndex(newIndex);
    }
  };

  const handleOpenPurchaseModal = (sub, defaultPlan = 'bundle') => {
    setSelectedSubject(sub);
    setModalSelectedPlan(defaultPlan);
    setIsUpsellOpen(true);
  };

  return (
    <div className="min-h-screen bg-black text-[#EDEDED] py-6 sm:py-10 px-3 sm:px-6 lg:px-8">
      <div className="max-w-6xl mx-auto">
        
        {/* Header Centered */}
        <div className="text-center max-w-4xl mx-auto mb-10 sm:mb-14 pb-6 border-b border-white/[0.08]">
          <div className="inline-flex items-center justify-center gap-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-xs font-mono text-emerald-400 mb-3 shadow-sm shadow-emerald-500/5">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
            <span>2027 ऑफिशियल डिजिटल नोट्स स्टोर · राहुल पटेल द्वारा लिखित</span>
          </div>
          <h1 className="text-3xl sm:text-5xl font-black text-white tracking-tight mb-2">
            आधिकारिक मास्टर डिजिटल नोट्स
          </h1>
          <p className="text-[#86868B] text-xs sm:text-base max-w-2xl mx-auto leading-relaxed mb-5">
            अनुसंधान-सत्यापित व्यावहारिक नोट्स। तेज़ डेस्क उपयोग के लिए <strong className="text-amber-300">₹22 चीट शीट</strong> या सम्पूर्ण <strong className="text-white">₹49 मास्टर बुक</strong> / <strong className="text-emerald-400">₹149 करियर सूट</strong> चुनें।
          </p>

          {/* Apple-Style Frosted Glass Sliding Switcher (₹22 Sheets vs ₹49 Books vs All) */}
          <div className="flex justify-center mt-5 mb-2">
            <div className="relative inline-flex items-center p-1 rounded-full bg-white/[0.04] backdrop-blur-2xl border border-white/[0.1] shadow-[0_8px_32px_rgba(0,0,0,0.45),inset_0_1px_1px_rgba(255,255,255,0.12)] w-full max-w-[380px]">
              <div
                aria-hidden="true"
                className="pointer-events-none absolute top-1 bottom-1 w-[calc(33.333%-4px)] rounded-full bg-white/[0.16] backdrop-blur-xl border border-white/30 shadow-[inset_0_1px_1px_rgba(255,255,255,0.35),0_2px_10px_rgba(0,0,0,0.3)] transition-all duration-500 ease-[cubic-bezier(0.22,1,0.36,1)]"
                style={{
                  left:
                    activeStoreTab === '22'
                      ? '4px'
                      : activeStoreTab === '49'
                      ? 'calc(33.333% + 1.33px)'
                      : 'calc(66.666% - 1.33px)',
                }}
              />
              <button
                type="button"
                onClick={() => setActiveStoreTab('22')}
                className={`relative z-10 w-1/3 py-2 px-2 rounded-full text-xs font-semibold transition-colors cursor-pointer flex items-center justify-center gap-1 ${
                  activeStoreTab === '22' ? 'text-white font-bold' : 'text-zinc-400 hover:text-white'
                }`}
              >
                <span>⚡ ₹22 शीट्स</span>
              </button>
              <button
                type="button"
                onClick={() => setActiveStoreTab('49')}
                className={`relative z-10 w-1/3 py-2 px-2 rounded-full text-xs font-semibold transition-colors cursor-pointer flex items-center justify-center gap-1 ${
                  activeStoreTab === '49' ? 'text-white font-bold' : 'text-zinc-400 hover:text-white'
                }`}
              >
                <span>📘 ₹49 बुक्स</span>
              </button>
              <button
                type="button"
                onClick={() => setActiveStoreTab('all')}
                className={`relative z-10 w-1/3 py-2 px-2 rounded-full text-xs font-semibold transition-colors cursor-pointer flex items-center justify-center gap-1 ${
                  activeStoreTab === 'all' ? 'text-white font-bold' : 'text-zinc-400 hover:text-white'
                }`}
              >
                <span>🌐 सभी ({SUBJECTS_HI.length})</span>
              </button>
            </div>
          </div>

          {/* Quick-Jump Navigation & Interactive Subject Switcher (for ₹49 section) */}
          {(activeStoreTab === '49' || activeStoreTab === 'all') && (
            <div className="flex items-center justify-center gap-1.5 sm:gap-2 mt-4 flex-wrap">
              <span className="text-[11px] font-mono text-[#86868B] mr-1 hidden sm:inline">ट्रैक चुनें:</span>
              {SUBJECTS_HI.map((s, idx) => (
                <button
                  key={s.id}
                  type="button"
                  onClick={() => scrollToSlide(idx)}
                  className={`px-3 py-1.5 rounded-full text-[11px] font-semibold transition-all active:scale-95 flex items-center gap-1.5 cursor-pointer ${
                    activeSlideIndex === idx
                      ? 'bg-emerald-500 text-black font-bold shadow-lg shadow-emerald-500/20'
                      : 'bg-white/[0.05] hover:bg-white/[0.1] border border-white/[0.08] text-white/80 hover:text-white'
                  }`}
                >
                  <span>{s.id === 'server2025' ? '⚡ सर्वर 2025' : s.id === 'ai' ? '🤖 AI मास्टर' : s.id === 'office-365' ? '📊 ऑफिस 365' : s.id === 'fundamentals' ? '💻 फंडामेंटल्स' : s.id === 'tally' ? '📈 टैली प्राइम' : '🌐 CCNA'}</span>
                </button>
              ))}
            </div>
          )}
        </div>

        {/* ⚡ SECTION 1 (HINDI): RTECHLAB ₹22 QUICK DESK REFERENCE STORE */}
        {(activeStoreTab === '22' || activeStoreTab === 'all') && (
          <div id="store-22" className="mb-12 scroll-mt-20">
            <div className="text-center mb-6 flex flex-wrap items-center justify-center gap-2.5">
              <button
                type="button"
                onClick={() => setShowReelModal(true)}
                className="inline-flex items-center gap-1.5 px-3.5 py-1 rounded-full bg-cyan-500/15 hover:bg-cyan-500/25 border border-cyan-400/35 text-xs font-mono text-cyan-300 font-semibold transition-all cursor-pointer active:scale-95"
              >
                <span>▶ 55s रील देखें</span>
              </button>
            </div>

            {/* Mobile Swipe Navigation & Counter for ₹22 Store (md:hidden) */}
            <div className="flex items-center justify-between px-1 mb-3.5 md:hidden">
              <div className="flex items-center gap-2">
                <span className="text-[11px] font-mono text-[#86868B]">
                  नोट्स <strong className="text-amber-400 font-bold">{activeSlide22Index + 1}</strong> / 8
                </span>
                <span className="text-[10px] font-mono text-amber-300/90 bg-amber-500/10 px-2 py-0.5 rounded-full border border-amber-500/20">
                  👈 स्वाइप करें 👉
                </span>
              </div>
              <div className="flex items-center gap-1.5">
                <button
                  type="button"
                  onClick={() => scrollToSlide22(Math.max(0, activeSlide22Index - 1))}
                  disabled={activeSlide22Index === 0}
                  className={`w-7 h-7 rounded-lg border text-xs flex items-center justify-center transition-all ${
                    activeSlide22Index === 0 ? 'border-white/5 text-white/20' : 'border-white/15 text-white bg-white/[0.06] active:scale-95'
                  }`}
                  aria-label="पिछला ₹22 नोट"
                >
                  ‹
                </button>
                <div className="flex items-center gap-1 px-1">
                  {Array.from({ length: 8 }).map((_, i) => (
                    <button
                      key={i}
                      type="button"
                      onClick={() => scrollToSlide22(i)}
                      className={`h-1.5 rounded-full transition-all ${activeSlide22Index === i ? 'w-4 bg-amber-400' : 'w-1.5 bg-white/20'}`}
                      aria-label={`₹22 नोट ${i + 1}`}
                    />
                  ))}
                </div>
                <button
                  type="button"
                  onClick={() => scrollToSlide22(Math.min(7, activeSlide22Index + 1))}
                  disabled={activeSlide22Index === 7}
                  className={`w-7 h-7 rounded-lg border text-xs flex items-center justify-center transition-all ${
                    activeSlide22Index === 7 ? 'border-white/5 text-white/20' : 'border-white/15 text-white bg-white/[0.06] active:scale-95'
                  }`}
                  aria-label="अगला ₹22 नोट"
                >
                  ›
                </button>
              </div>
            </div>

            <div
              ref={carousel22Ref}
              onScroll={handleCarousel22Scroll}
              className="flex md:grid md:grid-cols-2 xl:grid-cols-4 gap-4 sm:gap-5 max-w-7xl mx-auto overflow-x-auto md:overflow-x-visible snap-x snap-mandatory md:snap-none scrollbar-none pb-4 md:pb-0 px-2 sm:px-0 -mx-3 sm:mx-0 touch-auto [&>div]:shrink-0 [&>div]:w-[86vw] sm:[&>div]:w-[360px] md:[&>div]:w-auto [&>div]:snap-center md:[&>div]:snap-align-none"
              style={{ WebkitOverflowScrolling: 'touch' }}
            >
              {/* HINDI CARD 1: Tally Prime 2027 */}
              <div className="p-6 sm:p-8 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-white/[0.22] transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-400/20 font-semibold">
                      2 स्टाइल्स: मिनिमलिस्ट + हैंडरिटन
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-amber-400/10 text-amber-300 border border-amber-400/20">
                      बेस्टसेलर #1
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    Tally Prime 2027 — 22-पेज डेस्क रेफरेंस
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-amber-400 font-bold">✓</span><span><strong className="text-white">पूरा 22-पेज इंडेक्स, 28 ग्रुप्स</strong> व 24 वाउचर्स</span></li>
                    <li className="flex items-start gap-2"><span className="text-amber-400 font-bold">✓</span><span><strong className="text-white">GST इनवॉइस, Cheque BRS</strong> व TDS 26Q</span></li>
                    <li className="flex items-start gap-2"><span className="text-amber-400 font-bold">✓</span><span><strong className="text-white">5-पेज फ्री प्रीव्यू</strong> · दोनों स्टाइल्स शामिल</span></li>
                  </ul>
                  <div className="mb-5 flex flex-wrap items-center justify-center gap-2">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal(true)}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-cyan-500/15 hover:bg-cyan-500/25 border border-cyan-400/35 text-xs font-semibold text-cyan-300 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल प्रिव्यू देखें (5-पेज फ्री) →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      ₹1 / पेज
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal(true)}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ स्टाइल चुनें व ₹22 शीट लें</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · 5-पेज फ्री सैंपल · मिनिमलिस्ट व हैंडरिटन
                  </span>
                </div>
              </div>

              {/* HINDI CARD 2: Microsoft Office 365 */}
              <div className="p-6 sm:p-8 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-sky-400/30 transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट डेस्क एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.04] text-zinc-400 border border-white/5">
                      हिंदी · English · ગુજરાતી
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-sky-400/10 text-sky-300 border border-sky-400/20">
                      Word · Excel · PPT · Teams · Copilot
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    Microsoft Office 365 (22-पेज कम्प्लीट एडिशन)
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-sky-400 font-bold">✓</span><span><strong className="text-white">22 पेजेस (₹1/पेज):</strong> Word, Excel, PPT, Teams व Copilot</span></li>
                    <li className="flex items-start gap-2"><span className="text-sky-400 font-bold">✓</span><span><strong className="text-white">2 स्टाइल्स:</strong> Minimalist + सफेद हैंडरिटन नोटबुक</span></li>
                    <li className="flex items-start gap-2"><span className="text-sky-400 font-bold">✓</span><span><strong className="text-white">XLOOKUP, Dynamic Arrays,</strong> Power Query व Q&amp;A</span></li>
                  </ul>
                  <div className="mb-5 text-center">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal('office-365')}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/[0.05] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-sky-300 hover:text-sky-200 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल + 5-पेज फ्री PDF देखें →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      78% छूट
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal('office-365')}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ ₹22 एडिशन अनलॉक करें (स्टाइल चुनें)</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · EN / HI / GU · दोनों स्टाइल
                  </span>
                </div>
              </div>

              {/* HINDI CARD 3: Linux & Shell Mastery */}
              <div className="p-6 sm:p-8 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-emerald-400/30 transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट डेस्क एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-400/20 font-semibold">
                      2 स्टाइल्स: Minimalist + Handwritten
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-emerald-400/10 text-emerald-300 border border-emerald-400/20">
                      RHEL · Ubuntu · Fedora · Kali
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    Linux &amp; Shell Mastery (22-पेज एडिशन)
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-emerald-400 font-bold">✓</span><span><strong className="text-white">22 पेजेस (₹1/पेज):</strong> FHS, chmod, systemd व SSH</span></li>
                    <li className="flex items-start gap-2"><span className="text-emerald-400 font-bold">✓</span><span><strong className="text-white">2 स्टाइल्स:</strong> Minimalist + सफेद हैंडरिटन नोटबुक</span></li>
                    <li className="flex items-start gap-2"><span className="text-emerald-400 font-bold">✓</span><span><strong className="text-white">awk, sed, ufw, Bash,</strong> Docker व टॉप 10 Q&amp;A</span></li>
                  </ul>
                  <div className="mb-5 text-center">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal('linux')}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/[0.05] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-emerald-300 hover:text-emerald-200 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल + 5-पेज फ्री PDF देखें →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      78% छूट
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal('linux')}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ ₹22 एडिशन अनलॉक करें (स्टाइल चुनें)</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · EN / HI / GU · दोनों स्टाइल
                  </span>
                </div>
              </div>

              {/* HINDI CARD 4: Ethical Hacking & Cyber Security */}
              <div className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-rose-400/30 transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट डेस्क एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-400/20 font-semibold">
                      2 स्टाइल्स: Minimalist + Handwritten
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-rose-500/10 text-rose-300 border border-rose-500/20">
                      Kali · Nmap · OWASP · SOC
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    Ethical Hacking &amp; Security (22-पेज एडिशन)
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-rose-400 font-bold">✓</span><span><strong className="text-white">22 पेजेस (₹1/पेज):</strong> Kali लैब, Nmap व Wireshark</span></li>
                    <li className="flex items-start gap-2"><span className="text-rose-400 font-bold">✓</span><span><strong className="text-white">2 स्टाइल्स:</strong> Minimalist + सफेद हैंडरिटन नोटबुक</span></li>
                    <li className="flex items-start gap-2"><span className="text-rose-400 font-bold">✓</span><span><strong className="text-white">OWASP Top 10, SQLi,</strong> Burp, Metasploit व Q&amp;A</span></li>
                  </ul>
                  <div className="mb-5 text-center">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal('hacking')}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/[0.05] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-rose-300 hover:text-rose-200 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल + 5-पेज फ्री PDF देखें →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      78% छूट
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal('hacking')}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ ₹22 एडिशन अनलॉक करें (स्टाइल चुनें)</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · EN / HI / GU · दोनों स्टाइल
                  </span>
                </div>
              </div>

              {/* HINDI CARD 5: Cisco CCNA 200-301 & Networking */}
              <div className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-sky-400/30 transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट डेस्क एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-400/20 font-semibold">
                      2 स्टाइल्स: Minimalist + Handwritten
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-sky-500/10 text-sky-300 border border-sky-500/20">
                      OSI · Subnetting · OSPF · ACL
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    Cisco CCNA 200-301 (22-पेज एडिशन)
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-sky-400 font-bold">✓</span><span><strong className="text-white">22 पेजेस (₹1/पेज):</strong> OSI, IPv4/IPv6 व सबनेटिंग</span></li>
                    <li className="flex items-start gap-2"><span className="text-sky-400 font-bold">✓</span><span><strong className="text-white">2 स्टाइल्स:</strong> Minimalist + सफेद हैंडरिटन नोटबुक</span></li>
                    <li className="flex items-start gap-2"><span className="text-sky-400 font-bold">✓</span><span><strong className="text-white">VLANs, STP, OSPF, NAT/ACL</strong> व टॉप 10 Q&amp;A</span></li>
                  </ul>
                  <div className="mb-5 text-center">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal('ccna')}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/[0.05] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-sky-300 hover:text-sky-200 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल + 5-पेज फ्री PDF देखें →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      78% छूट
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal('ccna')}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ ₹22 एडिशन अनलॉक करें (स्टाइल चुनें)</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · EN / HI / GU · दोनों स्टाइल
                  </span>
                </div>
              </div>

              {/* HINDI CARD 6: AI Prompt Engineering & Generative AI */}
              <div className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-violet-400/30 transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट डेस्क एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-400/20 font-semibold">
                      2 स्टाइल्स: Minimalist + Handwritten
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-violet-500/10 text-violet-300 border border-violet-500/20">
                      Prompts · RAG · Agents · MCP
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    AI Prompt Engineering (22-पेज एडिशन)
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-violet-400 font-bold">✓</span><span><strong className="text-white">22 पेजेस (₹1/पेज):</strong> RCCTOF, CoT व Few-Shot</span></li>
                    <li className="flex items-start gap-2"><span className="text-violet-400 font-bold">✓</span><span><strong className="text-white">2 स्टाइल्स:</strong> Minimalist + सफेद हैंडरिटन नोटबुक</span></li>
                    <li className="flex items-start gap-2"><span className="text-violet-400 font-bold">✓</span><span><strong className="text-white">RAG, AI Agents, Excel/SQL</strong> प्रॉम्प्ट्स व Q&amp;A</span></li>
                  </ul>
                  <div className="mb-5 text-center">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal('ai')}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/[0.05] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-violet-300 hover:text-violet-200 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल + 5-पेज फ्री PDF देखें →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      78% छूट
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal('ai')}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ ₹22 एडिशन अनलॉक करें (स्टाइल चुनें)</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · EN / HI / GU · दोनों स्टाइल
                  </span>
                </div>
              </div>

              {/* HINDI CARD 7: Python Programming & Automation */}
              <div className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-blue-400/30 transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट डेस्क एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-400/20 font-semibold">
                      2 स्टाइल्स: Minimalist + Handwritten
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-blue-500/10 text-blue-300 border border-blue-500/20">
                      Core · OOP · Pandas · FastAPI
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    Python &amp; Automation (22-पेज एडिशन)
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-blue-400 font-bold">✓</span><span><strong className="text-white">22 पेजेस (₹1/पेज):</strong> डेटा टाइप्स, Dicts व OOP</span></li>
                    <li className="flex items-start gap-2"><span className="text-blue-400 font-bold">✓</span><span><strong className="text-white">2 स्टाइल्स:</strong> Minimalist + सफेद हैंडरिटन नोटबुक</span></li>
                    <li className="flex items-start gap-2"><span className="text-blue-400 font-bold">✓</span><span><strong className="text-white">Pandas, FastAPI, pytest</strong> व टॉप 10 Q&amp;A</span></li>
                  </ul>
                  <div className="mb-5 text-center">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal('python')}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/[0.05] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-blue-300 hover:text-blue-200 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल + 5-पेज फ्री PDF देखें →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      78% छूट
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal('python')}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ ₹22 एडिशन अनलॉक करें (स्टाइल चुनें)</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · EN / HI / GU · दोनों स्टाइल
                  </span>
                </div>
              </div>

              {/* HINDI CARD 8: Git & GitHub Mastery */}
              <div className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] backdrop-blur-2xl border border-white/[0.1] hover:border-orange-400/30 transition-all shadow-2xl text-center flex flex-col justify-between">
                <div>
                  <div className="flex items-center justify-center gap-2 flex-wrap mb-3">
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.06] text-zinc-200 font-semibold border border-white/10">
                      22-पेज कम्प्लीट डेस्क एडिशन · ₹1/पेज
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-cyan-500/10 text-cyan-300 border border-cyan-400/20 font-semibold">
                      2 स्टाइल्स: Minimalist + Handwritten
                    </span>
                    <span className="text-[10px] font-mono px-2.5 py-0.5 rounded-full bg-orange-500/10 text-orange-300 border border-orange-500/20">
                      Branching · PRs · Rebase · CI/CD
                    </span>
                  </div>
                  <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight mb-3 text-center">
                    Git &amp; GitHub Mastery (22-पेज एडिशन)
                  </h3>
                  <ul className="text-left text-xs sm:text-sm text-zinc-300 max-w-xs mx-auto space-y-1.5 mb-4">
                    <li className="flex items-start gap-2"><span className="text-orange-400 font-bold">✓</span><span><strong className="text-white">22 पेजेस (₹1/पेज):</strong> 3-Tree मॉडल व SSH कीज़</span></li>
                    <li className="flex items-start gap-2"><span className="text-orange-400 font-bold">✓</span><span><strong className="text-white">2 स्टाइल्स:</strong> Minimalist + सफेद हैंडरिटन नोटबुक</span></li>
                    <li className="flex items-start gap-2"><span className="text-orange-400 font-bold">✓</span><span><strong className="text-white">Reset/Revert/Reflog,</strong> Conflicts व Actions</span></li>
                  </ul>
                  <div className="mb-5 text-center">
                    <button
                      type="button"
                      onClick={() => setDualStyleModal('git')}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white/[0.05] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-orange-300 hover:text-orange-200 transition-all cursor-pointer"
                    >
                      <span>👁️ दोनों स्टाइल + 5-पेज फ्री PDF देखें →</span>
                    </button>
                  </div>
                </div>

                <div className="flex flex-col items-center justify-center max-w-xs mx-auto text-center w-full">
                  <div className="flex items-baseline justify-center gap-2 mb-2.5">
                    <span className="text-3xl sm:text-4xl font-black text-white">₹22</span>
                    <span className="text-sm font-mono text-zinc-500 line-through">₹99</span>
                    <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                      78% छूट
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDualStyleModal('git')}
                    className="btn-shine-2s w-full py-3 px-6 rounded-full bg-white hover:bg-zinc-200 text-black text-sm font-bold transition-all shadow-lg active:scale-95 cursor-pointer flex items-center justify-center gap-1.5"
                  >
                    <span>⚡ ₹22 एडिशन अनलॉक करें (स्टाइल चुनें)</span>
                    <span>→</span>
                  </button>
                  <span className="text-[11px] font-mono text-zinc-400 text-center mt-2.5">
                    22 पेजेस · EN / HI / GU · दोनों स्टाइल
                  </span>
                </div>
              </div>
            </div>
          </div>
        )}

        {(activeStoreTab === '49' || activeStoreTab === 'all') && (
        <>

        {/* Mobile Swipe Navigation & Track Counter (Visible on mobile only: md:hidden) */}
        <div className="flex items-center justify-between px-1 mb-3.5 md:hidden">
          <div className="flex items-center gap-2">
            <span className="text-[11px] font-mono text-[#86868B]">
              ट्रैक <strong className="text-emerald-400 font-bold">{activeSlideIndex + 1}</strong> of {SUBJECTS_HI.length}
            </span>
            <span className="text-[10px] font-mono text-emerald-400/80 bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
              👈 स्वाइप करें 👉
            </span>
          </div>
          <div className="flex items-center gap-1.5">
            <button
              type="button"
              onClick={() => scrollToSlide(Math.max(0, activeSlideIndex - 1))}
              disabled={activeSlideIndex === 0}
              className={`w-7 h-7 rounded-lg border text-xs flex items-center justify-center transition-all ${
                activeSlideIndex === 0 ? 'border-white/5 text-white/20' : 'border-white/15 text-white bg-white/[0.06] active:scale-95'
              }`}
              aria-label="Previous note"
            >
              ‹
            </button>
            <div className="flex items-center gap-1 px-1">
              {SUBJECTS_HI.map((_, i) => (
                <button
                  key={i}
                  type="button"
                  onClick={() => scrollToSlide(i)}
                  className={`h-1.5 rounded-full transition-all ${activeSlideIndex === i ? 'w-4 bg-emerald-400' : 'w-1.5 bg-white/20'}`}
                  aria-label={`Go to slide ${i + 1}`}
                />
              ))}
            </div>
            <button
              type="button"
              onClick={() => scrollToSlide(Math.min(SUBJECTS_HI.length - 1, activeSlideIndex + 1))}
              disabled={activeSlideIndex === SUBJECTS_HI.length - 1}
              className={`w-7 h-7 rounded-lg border text-xs flex items-center justify-center transition-all ${
                activeSlideIndex === SUBJECTS_HI.length - 1 ? 'border-white/5 text-white/20' : 'border-white/15 text-white bg-white/[0.06] active:scale-95'
              }`}
              aria-label="Next note"
            >
              ›
            </button>
          </div>
        </div>

        {/* 6 Official Tracks */}
        <div
          ref={carouselRef}
          onScroll={handleCarouselScroll}
          className="flex md:grid md:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-5 mb-10 overflow-x-auto md:overflow-x-visible snap-x snap-mandatory md:snap-none scrollbar-none pb-4 md:pb-0 px-2 sm:px-0 -mx-3 sm:mx-0 touch-auto"
          style={{ WebkitOverflowScrolling: 'touch' }}
        >
          {SUBJECTS_HI.map((sub, index) => (
            <div
              key={sub.id}
              className="relative p-5 sm:p-6 rounded-2xl sm:rounded-3xl bg-[#0D0D10] border border-white/[0.08] hover:border-emerald-500/40 transition-all flex flex-col justify-between group shadow-xl shrink-0 w-[86vw] sm:w-[360px] md:w-auto snap-center md:snap-align-none"
            >
              <div className="absolute top-3 left-4 text-[10px] font-mono text-white/30 font-bold">
                #{index + 1}
              </div>

              <div>
                <div className="flex items-center justify-between mb-3.5">
                  <span className="text-[10px] font-mono text-white/40 font-bold px-2 py-0.5 rounded bg-white/[0.04] border border-white/[0.06]">
                    ट्रैक #{index + 1}
                  </span>
                  <span className="text-[10px] font-mono font-bold px-2.5 py-0.5 rounded-full bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">
                    {sub.badge}
                  </span>
                </div>

                <div className="text-center mb-3">
                  <h3 className="text-lg font-bold text-white mb-1 group-hover:text-emerald-400 transition-colors">
                    {sub.title}
                  </h3>
                  <div className="text-[11px] font-mono text-emerald-400 mb-1 font-semibold line-clamp-1">
                    {sub.subtitle}
                  </div>
                  <div className="text-[10px] font-mono text-[#86868B] mb-2.5">
                    {sub.badgeSub}
                  </div>
                  <p className="text-xs text-[#86868B] leading-relaxed line-clamp-3">
                    {sub.desc}
                  </p>
                </div>

                <div className="p-2.5 rounded-xl bg-white/[0.03] border border-white/[0.06] mb-3 text-[10px] font-mono flex justify-between">
                  <span className="text-[#86868B]">कोर थ्योरी गाइड:</span>
                  <strong className="text-white">{sub.pages}</strong>
                </div>
              </div>

              <div className="space-y-2.5 pt-3 border-t border-white/[0.06]">
                <div className="flex items-baseline justify-between">
                  <div>
                    <div className="text-[10px] font-mono text-[#86868B]">कोर पास</div>
                    <div className="text-xl font-black text-white">₹49</div>
                  </div>
                  <div className="text-right">
                    <div className="text-[10px] font-mono text-emerald-400 font-bold">करियर सूट (+वॉल्ट)</div>
                    <div className="text-xs font-mono text-emerald-300 font-bold">₹149</div>
                  </div>
                </div>

                <Link
                  to="/notes"
                  className="w-full py-2.5 rounded-xl bg-gradient-to-r from-emerald-500 to-cyan-500 text-black text-xs font-black transition-all text-center block shadow-lg shadow-emerald-500/20"
                >
                  नोट्स व 5-पेज प्रिव्यू देखें →
                </Link>
              </div>
            </div>
          ))}
        </div>

        {/* Mobile Bottom Indicator & Slide Dots (md:hidden) */}
        <div className="flex md:hidden flex-col items-center justify-center gap-2 mb-10 -mt-4">
          <div className="flex items-center gap-1.5 bg-black/60 px-3 py-1.5 rounded-full border border-white/10 shadow-lg">
            {SUBJECTS_HI.map((s, i) => (
              <button
                key={i}
                type="button"
                onClick={() => scrollToSlide(i)}
                className={`h-2 rounded-full transition-all ${
                  activeSlideIndex === i ? 'w-6 bg-emerald-400' : 'w-2 bg-white/20 hover:bg-white/40'
                }`}
                aria-label={`Go to ${s.title}`}
              />
            ))}
          </div>
          <p className="text-[10px] font-mono text-[#86868B]">
            कार्ड्स को उंगली से बाएँ-दाएँ स्वाइप करें या ऊपर विषय चुनें
          </p>
        </div>
        </>
        )}

        {/* Official WhatsApp Community Card */}
        <div className="mt-12 mb-12">
          <WhatsAppCommunityCard />
        </div>

        {/* 49 vs 149 Comparison Framework in Hindi */}
        <div className="p-6 sm:p-10 rounded-3xl bg-gradient-to-b from-[#111116] to-[#0A0A0D] border border-white/[0.12] shadow-2xl">
          <div className="text-center max-w-3xl mx-auto mb-8">
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/30 text-xs font-mono font-bold mb-3">
              ⚖️ 49 vs 149 : छात्रों के लिए पारदर्शी निर्णय
            </span>
            <h2 className="text-2xl sm:text-4xl font-black text-white tracking-tight mb-2">
              89% छात्र ₹149 करियर एक्सेलेरेटर सूट क्यों चुनते हैं?
            </h2>
            <p className="text-xs sm:text-sm text-[#86868B] leading-relaxed mb-4">
              अगर आप केवल थ्योरी पढ़ना चाहते हैं तो ₹49 ठीक है। लेकिन यदि आप कैंपस प्लेसमेंट, टॉप MNC इंटरव्यू और <strong>₹5L से ₹15L+ CTC</strong> पैकेज क्रैक करना चाहते हैं, तो केवल ₹100 अतिरिक्त में सम्पूर्ण हथियार मिलते हैं।
            </p>
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-amber-500/15 border border-amber-400/30 text-amber-300 text-xs font-bold">
              <span>🎁</span>
              <span>मुफ़्त बोनस: ₹149 सूट चुनने पर ₹22 की 8-पेज डेस्क चीट शीट (EN/HI/GU) बिल्कुल FREE मिलेगी!</span>
            </div>
          </div>

          <div className="text-center">
            <Link
              to="/notes"
              className="inline-flex items-center gap-2 px-6 py-3.5 rounded-xl bg-gradient-to-r from-emerald-500 to-cyan-500 text-black text-sm font-black shadow-xl hover:opacity-95 transition-all"
            >
              <span>मुख्य स्टोर पेज पर जाएँ और लाइव प्रिव्यू देखें</span>
              <span>→</span>
            </Link>
          </div>
        </div>

        {/* Dual-Style Preview & Chooser Modal (Hindi — All 8 Subjects · 22 Pages) */}
        {dualStyleModal && (() => {
          const bookId = dualStyleModal === true ? 'tally' : dualStyleModal;
          const cfg = DUAL_22P_CONFIG_HI[bookId] || DUAL_22P_CONFIG_HI.tally;
          const langDir = selectedNoteLang === 'en' ? '' : `${selectedNoteLang}/`;
          const stylePrefix = selectedNoteStyle === 'minimalist' ? 'min' : 'hw';
          const langLabel = selectedNoteLang === 'hi' ? 'Hindi' : selectedNoteLang === 'gu' ? 'Gujarati' : 'English';
          const styleLabel = selectedNoteStyle === 'minimalist' ? 'Minimalist' : 'Handwritten';
          return (
          <div
            className="fixed inset-0 z-50 bg-black/85 backdrop-blur-md flex items-center justify-center p-3 sm:p-4 animate-fadeIn overflow-y-auto"
            onClick={() => setDualStyleModal(false)}
          >
            <div
              className="relative max-w-3xl w-full rounded-3xl bg-[#111216] border border-white/15 p-4 sm:p-6 shadow-2xl my-auto"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="flex items-start justify-between gap-3 mb-4">
                <div>
                  <span className="text-[10px] font-mono uppercase tracking-wider text-cyan-400 font-bold">22 पेजेस · ₹1 प्रति पेज · अपना पसंदीदा स्टाइल चुनें</span>
                  <h4 className="text-lg sm:text-xl font-bold text-white mt-0.5">{cfg.title} — दोनों एडिशन का प्रिव्यू</h4>
                </div>
                <button
                  type="button"
                  onClick={() => setDualStyleModal(false)}
                  className="w-8 h-8 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center text-sm font-bold cursor-pointer shrink-0"
                >
                  ✕
                </button>
              </div>

              <div className="grid grid-cols-3 gap-2 mb-3">
                {[
                  { id: 'hi', label: '🇮🇳 हिंदी (Hindi)', sub: 'सरल हिंदी भाषा' },
                  { id: 'gu', label: '🇮🇳 ગુજરાતી (Gujarati)', sub: 'સરળ ગુજરાતી ભાષા' },
                  { id: 'en', label: '🇬🇧 English', sub: 'English Edition' },
                ].map((l) => (
                  <button
                    key={l.id}
                    type="button"
                    onClick={() => setSelectedNoteLang(l.id)}
                    className={`px-2.5 py-2 rounded-xl border text-left transition-all cursor-pointer ${
                      selectedNoteLang === l.id
                        ? 'bg-emerald-500/20 border-emerald-400 text-white'
                        : 'bg-white/[0.03] border-white/10 text-zinc-400 hover:text-white'
                    }`}
                  >
                    <div className="text-[11px] sm:text-xs font-bold truncate">{l.label}</div>
                    <div className="text-[10px] font-mono text-zinc-400 truncate">{l.sub}</div>
                  </button>
                ))}
              </div>

              <div className="grid grid-cols-2 gap-2.5 mb-4">
                <button
                  type="button"
                  onClick={() => setSelectedNoteStyle('minimalist')}
                  className={`p-3 rounded-2xl border text-left transition-all cursor-pointer ${
                    selectedNoteStyle === 'minimalist'
                      ? 'bg-blue-500/20 border-blue-400 text-white'
                      : 'bg-white/[0.03] border-white/10 text-zinc-400 hover:text-white'
                  }`}
                >
                  <div className="text-xs sm:text-sm font-bold">🎨 2-Color Minimalist</div>
                  <div className="text-[11px] font-mono text-zinc-300 mt-0.5">डीप स्लेट + ब्लू · ऑफिस व प्रो प्रिंट</div>
                </button>
                <button
                  type="button"
                  onClick={() => setSelectedNoteStyle('handwritten')}
                  className={`p-3 rounded-2xl border text-left transition-all cursor-pointer ${
                    selectedNoteStyle === 'handwritten'
                      ? 'bg-amber-500/20 border-amber-400 text-white'
                      : 'bg-white/[0.03] border-white/10 text-zinc-400 hover:text-white'
                  }`}
                >
                  <div className="text-xs sm:text-sm font-bold">📓 Handwritten Notebook</div>
                  <div className="text-[11px] font-mono text-zinc-300 mt-0.5">सफेद रूल पेपर · विज़ुअल व कार्टून</div>
                </button>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 mb-4">
                <div className="rounded-2xl overflow-hidden border border-white/10 bg-white p-1.5">
                  <div className="text-[10px] font-mono text-zinc-600 font-bold px-1.5 pb-1">सैंपल पेज 2 · पूरा 22-पेज इंडेक्स ({langLabel})</div>
                  <img
                    src={`/previews/${cfg.folder}/${langDir}${stylePrefix}-p2.png`}
                    alt={`${cfg.title} Page 2 Preview (${langLabel})`}
                    className="w-full h-auto max-h-[36vh] object-contain mx-auto rounded-lg"
                  />
                </div>
                <div className="rounded-2xl overflow-hidden border border-white/10 bg-white p-1.5">
                  <div className="text-[10px] font-mono text-zinc-600 font-bold px-1.5 pb-1">{cfg.label2} ({langLabel})</div>
                  <img
                    src={`/previews/${cfg.folder}/${langDir}${stylePrefix}-${cfg.tag2}.png`}
                    alt={`${cfg.title} ${cfg.tag2} Preview (${langLabel})`}
                    className="w-full h-auto max-h-[36vh] object-contain mx-auto rounded-lg"
                  />
                </div>
              </div>

              <div className="flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-2.5 pt-2 border-t border-white/10">
                <a
                  href={`/downloads/${cfg.prefix}-5Page-Free-Preview-${styleLabel}-${langLabel}.pdf`}
                  download
                  className="px-4 py-2.5 rounded-full bg-white/10 hover:bg-white/20 border border-white/15 text-white text-xs sm:text-sm font-bold text-center transition-all"
                >
                  ⬇ 5-पेज फ्री प्रिव्यू ({styleLabel} · {langLabel})
                </a>
                <a
                  href={`/notes?book=${bookId}&plan=cheatsheet&style=${selectedNoteStyle}&lang=${selectedNoteLang}`}
                  className="btn-shine-2s px-5 py-2.5 rounded-full bg-white hover:bg-zinc-200 text-black text-xs sm:text-sm font-bold text-center transition-all"
                >
                  ⚡ फुल 22 पेजेस अनलॉक करें (₹22 · {styleLabel} · {langLabel}) →
                </a>
              </div>
            </div>
          </div>
          );
        })()}

        {/* 22rs Promo Reel Video Modal */}
        {showReelModal && (
          <div
            className="fixed inset-0 z-50 bg-black/85 backdrop-blur-md flex items-center justify-center p-4 animate-fadeIn"
            onClick={() => setShowReelModal(false)}
          >
            <div
              className="relative max-w-sm w-full rounded-3xl bg-[#111216] border border-white/15 p-4 shadow-2xl"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="flex items-center justify-between mb-3">
                <div>
                  <h4 className="text-sm font-bold text-white">₹22 डेस्क चीट शीट्स क्यों?</h4>
                  <p className="text-[11px] font-mono text-cyan-400">सभी 8 विषय · EN / HI / GU · 55s रील</p>
                </div>
                <button
                  type="button"
                  onClick={() => setShowReelModal(false)}
                  className="w-8 h-8 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center text-sm font-bold cursor-pointer"
                >
                  ✕
                </button>
              </div>
              <div className="rounded-2xl overflow-hidden border border-white/10 bg-black">
                <video
                  src="/videos/rtechlab-22rs-promo-reel.mp4"
                  controls
                  autoPlay
                  playsInline
                  className="w-full aspect-[9/16] max-h-[70vh] object-contain mx-auto"
                />
              </div>
              <div className="mt-3 flex items-center justify-between gap-2">
                <span className="text-[11px] font-mono text-zinc-400">1080×1920 वर्टिकल रील</span>
                <a
                  href="/videos/rtechlab-22rs-promo-reel.mp4"
                  download
                  className="px-3 py-1.5 rounded-full bg-white/10 hover:bg-white/20 text-white text-xs font-semibold transition-all"
                >
                  ⬇ MP4 डाउनलोड
                </a>
              </div>
            </div>
          </div>
        )}

        {/* Cover Page Preview Lightbox Modal */}
        {coverPreview && (
          <div
            className="fixed inset-0 z-50 bg-black/85 backdrop-blur-md flex items-center justify-center p-4 animate-fadeIn"
            onClick={() => setCoverPreview(null)}
          >
            <div
              className="relative max-w-md w-full rounded-3xl bg-[#111216] border border-white/15 p-4 shadow-2xl"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="flex items-center justify-between mb-3">
                <div>
                  <h4 className="text-sm font-bold text-white">{coverPreview.title}</h4>
                  <p className="text-[11px] font-mono text-zinc-400">{coverPreview.subtitle}</p>
                </div>
                <button
                  type="button"
                  onClick={() => setCoverPreview(null)}
                  className="w-8 h-8 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center text-sm font-bold cursor-pointer"
                >
                  ✕
                </button>
              </div>
              <div className="rounded-2xl overflow-hidden border border-white/10 bg-black">
                <img
                  src={coverPreview.image}
                  alt={coverPreview.title}
                  className="w-full h-auto max-h-[75vh] object-contain mx-auto"
                />
              </div>
            </div>
          </div>
        )}

      </div>
    </div>
  );
}

export default NotesHiPage;
