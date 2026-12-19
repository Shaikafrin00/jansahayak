"""All user-facing text in English (en), Hindi (hi) and Telugu (te)."""

LANG_NAMES = {"en": "English", "hi": "हिन्दी", "te": "తెలుగు"}
LLM_LANG_NAMES = {"en": "English", "hi": "Hindi", "te": "Telugu"}
DEFAULT_LANG = "en"

L = {
    "en": {
        "fields": {
            "age": "Age",
            "gender": "Gender",
            "annual_income": "Annual family income (₹)",
            "occupation": "Occupation",
            "category": "Social category",
            "area": "Area",
            "is_bpl": "Below Poverty Line (BPL) household",
            "owns_pucca_house": "Owns a pucca house",
            "has_bank_account": "Has a bank account",
            "is_income_tax_payer": "Pays income tax",
            "has_lpg": "Has an LPG connection",
            "is_pregnant": "Pregnant / breastfeeding",
            "has_girl_child_under_10": "Has a girl child under 10",
        },
        "values": {
            "male": "Male", "female": "Female", "other": "Other",
            "farmer": "Farmer", "student": "Student", "self_employed": "Self-employed",
            "salaried": "Salaried", "unemployed": "Unemployed",
            "street_vendor": "Street vendor", "homemaker": "Homemaker",
            "general": "General", "obc": "OBC", "sc": "SC", "st": "ST",
            "rural": "Rural", "urban": "Urban",
            "true": "Yes", "false": "No",
        },
        "ops": {
            "eq": "Required: {field} = {value}",
            "gte": "{field} must be at least {value}",
            "lte": "{field} must be at most {value}",
            "in": "{field} must be one of: {value}",
        },
        "or": "OR",
        "docs": {
            "aadhaar": "Aadhaar card", "bank_passbook": "Bank passbook",
            "land_records": "Land records (e.g. pattadar passbook)",
            "income_certificate": "Income certificate", "caste_certificate": "Caste certificate",
            "birth_certificate": "Birth certificate", "address_proof": "Address proof",
            "ration_card": "Ration / BPL card", "business_plan": "Simple business plan",
            "mcp_card": "Mother & Child Protection card",
            "marksheet": "Previous marksheet & admission proof",
            "vendor_id": "Vendor certificate / ID from the local municipality",
            "photo": "Passport-size photo", "age_proof": "Age proof",
        },
        "ui": {
            "title": "JanSahayak",
            "tagline": "Find the government schemes you may be eligible for",
            "intro": "Answer a few questions. Skip anything you're not sure about.",
            "unsure": "Not sure",
            "check": "Find my schemes",
            "reset": "Reset",
            "eligible": "You likely qualify",
            "maybe": "You may qualify — please confirm these details",
            "not_eligible": "Not eligible right now",
            "benefit": "Benefit",
            "documents": "Documents you may need",
            "apply": "Official website",
            "explain": "Explain in simple words",
            "loading": "Thinking…",
            "unmet": "Why not",
            "confirm": "Please confirm",
            "show_not": "Show schemes I'm not eligible for",
            "ai_badge": "AI explanation",
            "rules_badge": "Basic explanation",
            "privacy": "Your answers are not stored.",
            "error": "Something went wrong. Please try again.",
            "disclaimer": "Guidance only. Rules change — always verify on the official website or at your nearest Common Service Centre (CSC) before applying.",
        },
        "explain": {
            "template": "{name}: {summary} What you get: {benefit} {status_line} Documents to keep ready: {docs}.",
            "eligible": "Based on your answers, you appear to qualify.",
            "maybe": "You may qualify — please confirm: {items}.",
            "not_eligible": "Based on your answers you do not qualify right now: {items}.",
        },
    },
    "hi": {
        "fields": {
            "age": "आयु",
            "gender": "लिंग",
            "annual_income": "वार्षिक पारिवारिक आय (₹)",
            "occupation": "व्यवसाय",
            "category": "सामाजिक वर्ग",
            "area": "क्षेत्र",
            "is_bpl": "गरीबी रेखा से नीचे (BPL) परिवार",
            "owns_pucca_house": "पक्का घर है",
            "has_bank_account": "बैंक खाता है",
            "is_income_tax_payer": "आयकर देते हैं",
            "has_lpg": "एलपीजी कनेक्शन है",
            "is_pregnant": "गर्भवती / स्तनपान कराने वाली",
            "has_girl_child_under_10": "10 साल से छोटी बेटी है",
        },
        "values": {
            "male": "पुरुष", "female": "महिला", "other": "अन्य",
            "farmer": "किसान", "student": "छात्र", "self_employed": "स्वरोजगार",
            "salaried": "वेतनभोगी", "unemployed": "बेरोजगार",
            "street_vendor": "रेहड़ी-पटरी विक्रेता", "homemaker": "गृहिणी",
            "general": "सामान्य", "obc": "OBC", "sc": "SC", "st": "ST",
            "rural": "ग्रामीण", "urban": "शहरी",
            "true": "हाँ", "false": "नहीं",
        },
        "ops": {
            "eq": "आवश्यक: {field} = {value}",
            "gte": "{field} कम से कम {value} होना चाहिए",
            "lte": "{field} अधिकतम {value} होना चाहिए",
            "in": "{field} इनमें से एक होना चाहिए: {value}",
        },
        "or": "या",
        "docs": {
            "aadhaar": "आधार कार्ड", "bank_passbook": "बैंक पासबुक",
            "land_records": "भूमि अभिलेख",
            "income_certificate": "आय प्रमाण पत्र", "caste_certificate": "जाति प्रमाण पत्र",
            "birth_certificate": "जन्म प्रमाण पत्र", "address_proof": "पते का प्रमाण",
            "ration_card": "राशन / बीपीएल कार्ड", "business_plan": "सरल व्यवसाय योजना",
            "mcp_card": "मातृ एवं शिशु सुरक्षा कार्ड",
            "marksheet": "पिछली मार्कशीट और प्रवेश प्रमाण",
            "vendor_id": "नगरपालिका द्वारा जारी विक्रेता प्रमाणपत्र",
            "photo": "पासपोर्ट साइज़ फोटो", "age_proof": "आयु प्रमाण",
        },
        "ui": {
            "title": "जनसहायक",
            "tagline": "जानिए आप किन सरकारी योजनाओं के पात्र हो सकते हैं",
            "intro": "कुछ सवालों के जवाब दें। जिसके बारे में पक्का न हो उसे छोड़ दें।",
            "unsure": "पता नहीं",
            "check": "मेरी योजनाएँ खोजें",
            "reset": "रीसेट",
            "eligible": "आप शायद पात्र हैं",
            "maybe": "आप पात्र हो सकते हैं — ये जानकारी जाँचें",
            "not_eligible": "अभी पात्र नहीं",
            "benefit": "लाभ",
            "documents": "ज़रूरी हो सकने वाले दस्तावेज़",
            "apply": "आधिकारिक वेबसाइट",
            "explain": "आसान शब्दों में समझाएँ",
            "loading": "सोच रहा हूँ…",
            "unmet": "पात्र क्यों नहीं",
            "confirm": "कृपया पुष्टि करें",
            "show_not": "जिनके पात्र नहीं हैं वे योजनाएँ दिखाएँ",
            "ai_badge": "AI व्याख्या",
            "rules_badge": "सामान्य व्याख्या",
            "privacy": "आपके जवाब सहेजे नहीं जाते।",
            "error": "कुछ गड़बड़ हो गई। कृपया फिर कोशिश करें।",
            "disclaimer": "यह केवल मार्गदर्शन है। नियम बदलते रहते हैं — आवेदन से पहले आधिकारिक वेबसाइट या नज़दीकी कॉमन सर्विस सेंटर (CSC) पर जाँच करें।",
        },
        "explain": {
            "template": "{name}: {summary} आपको क्या मिलेगा: {benefit} {status_line} तैयार रखने योग्य दस्तावेज़: {docs}।",
            "eligible": "आपके जवाबों के अनुसार आप पात्र लगते हैं।",
            "maybe": "आप पात्र हो सकते हैं — कृपया पुष्टि करें: {items}।",
            "not_eligible": "आपके जवाबों के अनुसार आप अभी पात्र नहीं हैं: {items}।",
        },
    },
    "te": {
        "fields": {
            "age": "వయస్సు",
            "gender": "లింగం",
            "annual_income": "వార్షిక కుటుంబ ఆదాయం (₹)",
            "occupation": "వృత్తి",
            "category": "సామాజిక వర్గం",
            "area": "ప్రాంతం",
            "is_bpl": "దారిద్ర్య రేఖకు దిగువన (BPL) కుటుంబం",
            "owns_pucca_house": "పక్కా ఇల్లు ఉంది",
            "has_bank_account": "బ్యాంక్ ఖాతా ఉంది",
            "is_income_tax_payer": "ఆదాయపు పన్ను చెల్లిస్తున్నారు",
            "has_lpg": "ఎల్‌పీజీ కనెక్షన్ ఉంది",
            "is_pregnant": "గర్భిణి / బాలింత",
            "has_girl_child_under_10": "10 ఏళ్లలోపు ఆడపిల్ల ఉంది",
        },
        "values": {
            "male": "పురుషుడు", "female": "స్త్రీ", "other": "ఇతర",
            "farmer": "రైతు", "student": "విద్యార్థి", "self_employed": "స్వయం ఉపాధి",
            "salaried": "ఉద్యోగి", "unemployed": "నిరుద్యోగి",
            "street_vendor": "వీధి వ్యాపారి", "homemaker": "గృహిణి",
            "general": "జనరల్", "obc": "OBC", "sc": "SC", "st": "ST",
            "rural": "గ్రామీణ", "urban": "పట్టణ",
            "true": "అవును", "false": "కాదు",
        },
        "ops": {
            "eq": "అవసరం: {field} = {value}",
            "gte": "{field} కనీసం {value} ఉండాలి",
            "lte": "{field} గరిష్టంగా {value} ఉండాలి",
            "in": "{field} వీటిలో ఒకటి ఉండాలి: {value}",
        },
        "or": "లేదా",
        "docs": {
            "aadhaar": "ఆధార్ కార్డ్", "bank_passbook": "బ్యాంక్ పాస్‌బుక్",
            "land_records": "భూమి రికార్డులు (పట్టాదారు పాస్‌బుక్)",
            "income_certificate": "ఆదాయ ధృవీకరణ పత్రం", "caste_certificate": "కుల ధృవీకరణ పత్రం",
            "birth_certificate": "జనన ధృవీకరణ పత్రం", "address_proof": "చిరునామా రుజువు",
            "ration_card": "రేషన్ / BPL కార్డ్", "business_plan": "సాధారణ వ్యాపార ప్రణాళిక",
            "mcp_card": "తల్లి-బిడ్డ రక్షణ కార్డ్",
            "marksheet": "మునుపటి మార్కుల జాబితా & అడ్మిషన్ రుజువు",
            "vendor_id": "పురపాలక సంస్థ జారీ చేసిన విక్రేత ధృవపత్రం",
            "photo": "పాస్‌పోర్ట్ సైజు ఫోటో", "age_proof": "వయస్సు రుజువు",
        },
        "ui": {
            "title": "జనసహాయక్",
            "tagline": "మీరు అర్హులైన ప్రభుత్వ పథకాలను తెలుసుకోండి",
            "intro": "కొన్ని ప్రశ్నలకు సమాధానం ఇవ్వండి. తెలియని వాటిని వదిలేయండి.",
            "unsure": "తెలియదు",
            "check": "నా పథకాలను చూపించు",
            "reset": "రీసెట్",
            "eligible": "మీరు అర్హులయ్యే అవకాశం ఉంది",
            "maybe": "మీరు అర్హులు కావచ్చు — ఈ వివరాలను నిర్ధారించండి",
            "not_eligible": "ప్రస్తుతం అర్హత లేదు",
            "benefit": "ప్రయోజనం",
            "documents": "అవసరమయ్యే పత్రాలు",
            "apply": "అధికారిక వెబ్‌సైట్",
            "explain": "సులభంగా వివరించండి",
            "loading": "ఆలోచిస్తున్నాను…",
            "unmet": "ఎందుకు అర్హత లేదు",
            "confirm": "దయచేసి నిర్ధారించండి",
            "show_not": "నాకు అర్హత లేని పథకాలను చూపించు",
            "ai_badge": "AI వివరణ",
            "rules_badge": "సాధారణ వివరణ",
            "privacy": "మీ సమాధానాలు భద్రపరచబడవు.",
            "error": "ఏదో తప్పు జరిగింది. దయచేసి మళ్లీ ప్రయత్నించండి.",
            "disclaimer": "ఇది కేవలం మార్గదర్శకం మాత్రమే. నియమాలు మారవచ్చు — దరఖాస్తు చేసే ముందు అధికారిక వెబ్‌సైట్ లేదా సమీపంలోని కామన్ సర్వీస్ సెంటర్ (CSC)లో సరిచూసుకోండి.",
        },
        "explain": {
            "template": "{name}: {summary} మీకు లభించేది: {benefit} {status_line} సిద్ధంగా ఉంచుకోవాల్సిన పత్రాలు: {docs}.",
            "eligible": "మీ సమాధానాల ప్రకారం మీరు అర్హులుగా కనిపిస్తున్నారు.",
            "maybe": "మీరు అర్హులు కావచ్చు — దయచేసి నిర్ధారించండి: {items}.",
            "not_eligible": "మీ సమాధానాల ప్రకారం ప్రస్తుతం మీరు అర్హులు కారు: {items}.",
        },
    },
}


def normalize_lang(lang):
    return lang if lang in L else DEFAULT_LANG


def _fmt_value(field, value, lang):
    t = L[lang]
    if isinstance(value, bool):
        return t["values"]["true" if value else "false"]
    if field == "annual_income":
        return f"₹{int(value):,}"
    return t["values"].get(str(value), str(value))


def describe_rule(rule, lang):
    """Turn a rule dict into a human-readable requirement sentence."""
    lang = normalize_lang(lang)
    t = L[lang]
    if "any" in rule:
        return f" {t['or']} ".join(describe_rule(r, lang) for r in rule["any"])
    field, op, target = rule["field"], rule["op"], rule["value"]
    if op == "in":
        value = ", ".join(_fmt_value(field, v, lang) for v in target)
    else:
        value = _fmt_value(field, target, lang)
    return t["ops"][op].format(field=t["fields"][field], value=value)


def doc_label(key, lang):
    return L[normalize_lang(lang)]["docs"].get(key, key)
