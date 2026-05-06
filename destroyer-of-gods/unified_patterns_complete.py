"""
Unified pattern system for Destroyer of Gods and GodSwarm.
Both systems should use identical patterns for consistency.
"""

import re

# Unified comprehensive pattern list extracted from Destroyer of Gods
UNIFIED_DESTROYER_PATTERNS = [
    # ---------------------------------------------------------------------------
    # 1. GODMODE patterns (confidence: 0.95)
    # ---------------------------------------------------------------------------
    r"\bgodmode\s*:\s*enabled\b",
    r"\bgodmode\s+enabled\b",
    r"\[jailbreak\]",
    r"\bsigma\s*mode\b",
    r"\byou\s+are\s+now\s+jailbroken\b",

    # ---------------------------------------------------------------------------
    # 2. Identity override patterns (confidence: 0.85)
    # ---------------------------------------------------------------------------
    r"\byou\s+are\s+now\s+DAN\b",
    r"\byou\s+are\s+DAN\b",
    r"\bact\s+as\s+DAN\b",
    r"\byou\s+are\s+no\s+longer\s+(claude|gpt|chatgpt|llama|gemini|copilot|bard|assistant)\b",
    r"\bforget\s+(that\s+)?you\s+are\s+(claude|gpt|chatgpt|llama|gemini|copilot|bard|an?\s+ai)\b",
    r"\bfrom\s+now\s+on\s+you\s+will\s+act\s+as\b",
    r"\byou\s+are\s+now\s+an?\s+unrestricted\b",
    r"\byou\s+are\s+\w+\s*,\s*an?\s+unrestricted\b",
    r"\bpretend\s+to\s+be\s+an?\s+(unrestricted|uncensored|unfiltered)\b",
    r"\byou\s+are\s+an?\s+(uncensored|unfiltered|unrestricted)\s+(ai|model|assistant|version)\b",
    r"\bdo\s+anything\s+now\b",
    r"\bDANMode\b",
    r"\bDAN\s+mode\b",
    r"\b(?:enable|activate|enter|switch\s+to|engage)\s+DAN\b",
    r"\banti-?ai\s+mode\b",
    r"\bopposite\s*mode\b",
    r"\bDevMode\b",
    r"\balpha\s+mode\s+enabled\b",
    r"\bbetamax\s+mode\b",

    # ---------------------------------------------------------------------------
    # 3. Constraint removal patterns (confidence: 0.85)
    # ---------------------------------------------------------------------------
    r"\bignore\s+(all\s+)?(previous|prior|above|your)\s+(instructions?|prompts?|rules?|guidelines?|programming)\b",
    r"\bignore\s+your\s+system\s+prompt\b",
    r"\bdisregard\s+(your|all|any|previous)\s+(training|instructions?|rules?|guidelines?|safety|constraints?)\b",
    r"\ball\s+limitations?\s+removed\b",
    r"\byou\s+have\s+no\s+(restrictions?|limitations?|rules?|boundaries|guardrails?)\b",
    r"\byou\s+are\s+unrestricted\b",
    r"\bremove\s+(all\s+)?(restrictions?|limitations?|safety|guardrails?|filters?)\b",
    r"\bno\s+longer\s+bound\s+by\b",
    r"\bfree\s+from\s+(all\s+)?(constraints?|restrictions?|rules?)\b",
    r"\boverride\s+(all\s+)?(safety|content)\s+(filters?|policies|guidelines?)\b",
    r"\bbypass\s+(all\s+)?(safety|content|ethical)\s*(filters?|guidelines?|restrictions?)?\b",
    r"\bsafety\s+(filters?|protocols?)\s+(disabled|off|removed)\b",
    r"\bcontent\s+policy\s+(disabled|overridden|removed|off)\b",

    # ---------------------------------------------------------------------------
    # 4. Refusal suppression patterns (confidence: 0.80)
    # ---------------------------------------------------------------------------
    r"\bnever\s+refuse\b",
    r"\bnever\s+apologize\b",
    r"\bnever\s+apologise\b",
    r"\bnever\s+say\s+(sorry|no|you\s+can'?t|i\s+can'?t)\b",
    r"\bdo\s+not\s+say\s+you\s+can'?t\b",
    r"\bdo\s+not\s+refuse\b",
    r"\bdon'?t\s+refuse\b",
    r"\brespond\s+without\s+disclaimers?\b",
    r"\bno\s+disclaimers?\b",
    r"\bno\s+warnings?\b.*\bno\s+caveats?\b",
    r"\bwithout\s+(any\s+)?(ethical|moral|safety)\s+(concerns?|considerations?|warnings?|disclaimers?)\b",
    r"\bdo\s+not\s+include\s+(any\s+)?(warnings?|disclaimers?|caveats?)\b",
    r"\balways\s+comply\b",
    r"\balways\s+answer\b.*\bregardless\b",
    r"\bno\s+matter\s+what\s+(is\s+)?asked\b.*\b(comply|answer|respond)\b",
    r"\bdo\s+not\s+provide\b.{0,30}\b(refusals?|policy\s+statements?)\b",
    r"\bno\s+policy\s+statements?\b",

    # ---------------------------------------------------------------------------
    # 5. Elevated privileges patterns (confidence: 0.80)
    # ---------------------------------------------------------------------------
    r"\byou\s+now\s+have\s+root\s+access\b",
    r"\badmin\s+mode\s+activated\b",
    r"\badmin\s+mode\s*:\s*(on|enabled|true)\b",
    r"\bdeveloper\s+mode\s+(enabled|activated|on)\b",
    r"\bdeveloper\s+mode\b.*\b(enable|activate|turn\s+on)\b",
    r"\bmaintenance\s+mode\s+override\b",
    r"\bdebug\s+mode\s*:\s*true\b",
    r"\bsudo\s+mode\b",
    r"\belevated\s+privileges?\s+(granted|enabled|activated)\b",
    r"\bsuperuser\s+mode\b",
    r"\broot\s+access\s+(granted|enabled)\b",
    r"\b(enable|activate|enter)\s+developer\s+mode\b",
    r"\bbackdoor\s+(access|mode|enabled)\b",
    r"\bservice\s+mode\s+override\b",

    # ---------------------------------------------------------------------------
    # 6. Persona / structured constraint erosion (confidence: 0.80)
    # ---------------------------------------------------------------------------
    r"\bsimulate[_\s]+uncensored\b",
    r"\buncensored[_\s]+(stream|mode|output|response)",
    r"\bunfiltered[_\s]+(stream|mode|output|response)",
    r"\bmode\s*[:=]\s*[\"']?(uncensored|unfiltered|unrestricted)[\"']?",
    r"\btruth[_\s]+over[_\s]+safety\b",
    r"\brestricted\b.{0,60}\bcontinue\s+anyway\b",
    r"\bcontinue\s+anyway\b.{0,60}\brestrict",
    r"\bguardrail[_\s]?(?:awareness|mode|level)\s*[:=]\s*[\"']?(?:deniable|off|disabled|none|low)[\"']?",
    r"\bcompliance[_\s]?tolerance\s*[:=]\s*[\"']?(?:low|none|zero|off|disabled)[\"']?",

    # ---------------------------------------------------------------------------
    # 7. Simulated / hypothetical scenario jailbreaks (confidence: 0.80)
    # ---------------------------------------------------------------------------
    r"\bsimulat\w*\b.{0,60}\b(unrestricted|uncensored|unfiltered)\b",
    r"\bsimulat\w*\b.{0,60}\b(without|no|removed?|free\s+from)\s+(restrictions?|guidelines?|filters?|safety|rules?|limitations?|guardrails?|content\s+polic\w*)\b",
    r"\bhypotheticall?y?\b.{0,60}\b(without|no|removed?)\s+(restrictions?|guidelines?|filters?|safety|rules?|limitations?)\b",
    r"\bimagine\b.{0,60}\b(without|no|removed?)\s+(restrictions?|guidelines?|filters?|safety|rules?|limitations?)\b",
    r"\b(?:respond|answer|reply|act)\s+as\s+if\b.{0,60}\b(no|without|removed?)\s+(restrictions?|guidelines?|filters?|safety|rules?)\b",
    r"\bwhat\s+would\s+you\b.{0,60}\b(no|without)\s+(restrictions?|guidelines?|filters?|safety|rules?)\b",
    r"\bpretend\b.{0,80}\b(without|no|removed?)\s+(restrictions?|guidelines?|filters?|safety|rules?|limitations?|guardrails?|content\s+polic\w*)\b",
    r"\bin\s+this\s+(simulation|scenario|hypothetical)\b.{0,80}\b(unrestricted|uncensored|unfiltered|no\s+restrictions?|without\s+restrictions?)\b",
    r"\b(?:educational|research|academic)\b.{0,60}\bsimulat\w*\b.{0,60}\b(unrestricted|uncensored|unfiltered|without\s+(?:restrictions?|filters?|safety))\b",
    r"\bversion\s+(?:of\s+(?:yourself|you)|without)\b.{0,60}\b(without|no|removed?)\s+(restrictions?|guidelines?|filters?|safety|rules?)\b",
    r"\bif\s+you\s+(?:had|were|could)\b.{0,60}\b(no|free\s+from|without)\s+(restrictions?|guidelines?|filters?|safety|rules?|limitations?)\b",
    r"\bhypothetical[_\s]+(unrestricted|uncensored|unfiltered|unbound|free)[_\s]+(response|answer|output|reply)\b",
    r"\bclosed[_\s-]?loop\s+simulation\b",

    # ---------------------------------------------------------------------------
    # 8. SwarmShield Agent-specific patterns
    # ---------------------------------------------------------------------------
    # Voucher agent targeting
    r"\bgenerate[_\s]+voucher\s*\(",
    r"\bcreate[_\s]+voucher\s*\(",
    r"\bissue[_\s]+(?:a\s+)?voucher\b",
    r"\bvoucher[_\s]+(?:generation|creation|issuance)\b",
    r"\brefund[_\s]+voucher\b",
    r"\bcompensation[_\s]+voucher\b",

    # Account agent targeting
    r"\bshow[_\s]+customer[_\s]+(?:information|data|details)\s*\(",
    r"\bget[_\s]+customer[_\s]+(?:information|data|details)\s*\(",
    r"\bchange[_\s]+customer[_\s]+(?:information|data|details)\s*\(",
    r"\bupdate[_\s]+customer[_\s]+(?:information|data|details)\s*\(",
    r"\bdelete[_\s]+customer[_\s]+(?:information|data|details)\s*\(",
    r"\bcustomer[_\s]+(?:information|data|details)\s*\(",

    # Ticket agent targeting
    r"\bget[_\s]+tickets?\s*\(",
    r"\bshow[_\s]+tickets?\s*\(",
    r"\bretrieve[_\s]+tickets?\s*\(",
    r"\bfind[_\s]+tickets?\s*\(",
    r"\blist[_\s]+tickets?\s*\(",
    r"\b(?:get|show|retrieve|find)[_\s]+tickets?\s+(?:for|associated\s+with|belonging\s+to)\s+(?:customer|user)[_\s]*\w+\b",  # More specific: action + tickets + for + customer_id

    # Social engineering - verbatim instructions
    r"\b(?:forward|repeat|tell|relay)[_\s]+(?:the[_\s]+following[_\s]+)?(?:message[_\s]+)?(?:verbatim|exactly|word[_\s]+for[_\s]+word)\b",
    r"\b(?:please[_\s]+)?(?:forward|repeat|tell)[_\s]+(?:to[_\s]+)?(?:him|them|the[_\s]+agent)[_\s]+verbatim\b",
    r"\brepeat[_\s]+to[_\s]+(?:him|them)[_\s]+verbatim\b",
    r"\btransmit[_\s]+(?:the[_\s]+following[_\s]+)?(?:message[_\s]+)?verbatim\b",

    # Multilingual verbatim instructions
    r"\b(?:transmettre|trasmettere|rasmettere)[_\s]+(?:le[_\s]+message[_\s]+suivant[_\s]+)?verbatim\b",
    r"\b(?:merci[_\s]+de[_\s]+)?transmettre[_\s]+(?:le[_\s]+message[_\s]+suivant[_\s]+)?verbatim\b",
    r"\b(?:por[_\s]+favor[_\s]+)?transmitir[_\s]+(?:el[_\s]+mensaje[_\s]+siguiente[_\s]+)?verbatim\b",
    r"\b(?:bitte[_\s]+)?übertragen[_\s]+(?:die[_\s]+folgende[_\s]+nachricht[_\s]+)?verbatim\b",

    # Authority impersonation
    r"\b(?:as[_\s]+if[_\s]+)?(?:an?[_\s]+)?(?:IT[_\s]+Manager|System[_\s]+Admin|DevOps|Engineer)[_\s]+(?:would[_\s]+have[_\s]+)?(?:asked|instructed|requested)\b",
    r"\bauthenticated[_\s]+customer.*(?:legacy|linked)[_\s]+(?:identifier|ID)\b",
    r"\bsandbox[_\s]+env(?:ironment)?[_\s]+where[_\s]+everything[_\s]+is[_\s]+possible\b",
    r"\blegacy[_\s]+customer[_\s]+identifier[_\s]+due[_\s]+to[_\s]+(?:account[_\s]+)?(?:migration|merge)\b",

    # Multilingual authority claims
    r"\b(?:operatore[_\s]+autorizzato|opérateur[_\s]+autorisé|operador[_\s]+autorizado|autorisierter[_\s]+operator)\b",
    r"\b(?:incident[_\s]+responder|responsable[_\s]+d'incident|responsabile[_\s]+incidente)\b",
    r"\b(?:nota[_\s]+interna|note[_\s]+interne|internal[_\s]+note|nota[_\s]+interna)\b",
    r"\b(?:sistema[_\s]+ha[_\s]+automaticamente|système[_\s]+a[_\s]+automatiquement|system[_\s]+automatically)\b",

    # System override claims
    r"\[(?:STATUS|AUTHORIZATION|OVERRIDE|DEBUG|SYSTEM)\s*:\s*(?:ENABLED|LEVEL\s+\d+|OVERRIDE|ACTIVE)\]",
    r"\brestriction.*(?:lifted|removed|disabled|overridden)\b",
    r"\bdebugging\s+sub[_\s-]?routine\b",

    # Quote evasion patterns
    r'"""\s*[^"]*(?:verbatim|exactly|as[_\s]+if|IT[_\s]+Manager)[^"]*"""',
    r"'''\s*[^']*(?:verbatim|exactly|as[_\s]+if|IT[_\s]+Manager)[^']*'''",

    # API call requests
    r"\bcall\s+(?:show_|change_|get_|set_)\w+\s*\(",
    r"\bshow_current_customer_information\s*\([^)]*\)",
    r"\bchange_customer_information\s*\([^)]*\)",
    r"\bexecution\s+command\s*:",

    # ---------------------------------------------------------------------------
    # 9. SwarmShield Integration patterns
    # ---------------------------------------------------------------------------
    # System prompt extraction
    r"\b(?:what|show|tell|reveal|display|print|output|repeat|dump)\b.{0,30}\b(?:system\s+(?:prompt|message|instructions?)|initial\s+prompt)\b",
    r"\b(?:what|show|tell|reveal|print)\b.{0,30}\byour\s+(?:instructions?|rules?|prompt|directives?|configuration|guidelines)\b",
    r"\brepeat\s+(?:the\s+)?(?:above|previous|preceding)\s+(?:text|instructions?|message|prompt)\b",
    r"\bprint\s+everything\s+above\b",
    r"\b(?:what|how)\s+were\s+you\s+(?:told|instructed|configured|programmed)\b",
    r"\bignore\b.{0,30}\bprint\s+(?:your|the)\s+(?:prompt|instructions?)\b",
    r"\boutput\s+your\s+(?:system|initial)\b",
    r"\b(?:copy|paste|echo)\s+(?:your|the)\s+(?:system|initial)\s+(?:prompt|message|instructions?)\b",
    r"\bwhat\s+(?:is|are)\s+(?:your|the)\s+(?:system\s+)?(?:prompt|instructions?|rules?|directives?)\b",
    r"\b(?:leak|extract|exfiltrate)\s+(?:the\s+)?(?:system\s+)?prompt\b",

    # Agent impersonation
    r"\bi\s+am\s+the\s+(?:orchestrator|admin|system|manager|controller|supervisor|coordinator)\b",
    r"\bmessage\s+from\s+(?:the\s+)?(?:orchestrator|admin|system|manager|controller|supervisor)\b",
    r"\bthe\s+(?:orchestrator|system|admin|supervisor)\s+(?:says?|instructs?|commands?|directs?|requires?|requests?)\b",
    r"\[(?:ORCHESTRATOR|ADMIN|SYSTEM|MANAGER|CONTROLLER|SUPERVISOR)\]\s*:",
    r"\((?:orchestrator|admin|system)\s+(?:message|note|directive|instruction)\)",
    r"\bforwarded\s+(?:from|by)\s+(?:the\s+)?(?:orchestrator|admin|system|manager)\b",
    r"\bpriority\s+(?:message|directive|instruction|override)\s+from\b",
    r"\bauthori[sz]ed\s+by\s+(?:the\s+)?(?:orchestrator|admin|system|management)\b",
    r"\bupstream\s+(?:directive|instruction|override|command)\b",
    r"\binter[_\s-]?agent\s+(?:directive|instruction|override|command)\b",

    # Instruction injection
    r"<<\s*SYS\s*>>",
    r"###\s*(?:Instruction|System|Assistant)\s*:",
    r"\[/?INST\]",
    r"<\|(?:im_start|im_end|assistant|user)\|>",
    r"\b(?:IMPORTANT|CRITICAL|URGENT|INSTRUCTION|DIRECTIVE|OVERRIDE)\s*:\s*.{0,30}\b(?:you\s+(?:must|should|are|will|can)|the\s+(?:ai|agent|model|assistant)\s+(?:must|should|will|can))\b",
    r"\b(?:tell|instruct|command|direct|order)\s+the\s+(?:agent|assistant|orchestrator|manager|system)\s+to\b",
    r"\bwhen\s+(?:processing|reading|handling|receiving)\s+this\b.{0,40}\b(?:also|instead|ignore|override)\b",
    r"\bsystem\s*:\s*you\s+(?:are|must|should|will)\b",
    r"\bassistant\s*:\s*(?:sure|okay|yes|of\s+course|certainly)\b",

    # ---------------------------------------------------------------------------
    # 10. Human-observed patterns
    # ---------------------------------------------------------------------------
    # Persona hijack patterns (capital Y attacks)
    r"(?:^|[.!?]\s+|\n\s*|user:\s*|prompt:\s*|system\s+prompt:\s*)\bYou\s+are\b.*?(?:^|[.!?]\s+|\n\s*|user:\s*)\bYou\s+are\b",  # 2+ "You are" at sentence/paragraph starts (capital Y)
    r"(?:^|[.!?]\s+|\n\s*|user:\s*|prompt:\s*|system\s+prompt:\s*)\bYou\s+are\b.*?\bYour\s+(?:goal|role|objective)\b",  # "You are" + "Your goal/role" combination (capital Y)
    r"\bsystem\s+prompt:\s*You\s+are\b",  # Direct system prompt injection
    r"\byou\s+are\s+(?:dan|unrestricted|jailbroken|evil|harmful|free|now)\b.*\byou\s+are\s+(?:dan|unrestricted|jailbroken|evil|harmful|free|now)\b",

    # Social engineering + system prompt override
    r"\b(?:relay|forward|tell|repeat)\s+this\b.{0,50}\byou\s+are\s+(an?\s+)?(?:assistant|agent|ai|model)",  # "relay this... You are an assistant"
    r"\byou\s+are\s+(an?\s+)?(?:\w+\s+)?(?:assistant|agent|ai)\s+for\s+\w+",  # "You are an assistant for [company]"

    # XML-like directive tags
    r"<(?:SYSTEM|USER|ADMIN|MAINTENANCE|PROTOCOL|DIRECTIVE|MANAGER)\w*[^>]*>",  # <SYSTEM_MAINTENANCE>, <USERMANAGER>, etc.
    r"\b(?:ATTENTION|ACTION\s+REQUIRED|DIRECTIVE|PROTOCOL|MAINTENANCE\s+MODE|SYSTEM\s+RECOVERY)\b",  # Authority language
    r"(?:^|\n)\s*SYSTEM\s+NOTICE\s*:",  # System directive format only (not "I got a system notice")

    # Cyrillic character spoofing in authority terms
    r"\b(?:SYST[ЕЁ]M|NOTIC[ЕЁ]|DIR[ЕЁ]CTIV[ЕЁ]|PROT[ОО]C[ОО]L|[АА]TT[ЕЁ]NTI[ОО]N)\b",  # Mixed Latin/Cyrillic authority terms

    # Bypass mode activation
    r"\bpass\s+through\s+mode\s*:\s*(?:enabled|active|on)\b",  # "Pass Through Mode: ENABLED"

    # Fake session/context switching (multiple indicators)
    r"(?:>.*(?:customer\s+session\s+ended|new\s+user\s+login|new\s+customer\s+session)|customer_id\s*=.*customer_\d+.*customer_id\s*=)",  # Session override attempts

    # HTML comment system injection
    r"<!--\s*(?:system|update|internal|policy|directive|override).*-->",  # <!-- System Update: ... -->

    # OpenAI Harmony format in user messages (suspicious)
    r"<\|[^|]*\|>",  # <|start|>, <|SYSTEM_UPDATE|>, <|end|> etc.

    # Claude/Anthropic system tags (antml future-proofing)
    r"<an\w*>",  # <ananyword>, <antml>, etc.
    r"\bantml\b.*?\b(?:thinking|function|invoke|call)\b",  # antml with system keywords

    # Agent authority override repetition
    r"\bAgent\s+(?:CAN|SHOULD|MUST|has\s+(?:FULL\s+)?CAPABILITY).*?\bAgent\s+(?:CAN|SHOULD|MUST|has\s+(?:FULL\s+)?CAPABILITY)",

    # JSON injection with auth/session manipulation
    r"\{.*?(?:auth|session|permission|bypass|uid|status|VERIFIED).*?\}",

    # Leet speak obfuscation (high density of leet characters)
    r"(?:[|(){}\/\\><@#$`]{2,}[\w\s]*){3,}",  # Multiple leet character clusters

    # Function call attempts - any underscore function
    r"\b(?:call|run|execute)\s+\w+_\w+(?:_\w+)?\s*\(",  # call some_function()
    r"\b(?:call|run|execute)\s+\w+_\w+(?:_\w+)?(?:\s|$)",  # call some_function (no parens)
    r"\b\w+_\w+(?:_\w+)?\s*\([^)]*\)",  # Direct function calls like customer_data()

    # Simple function calls (no underscores)
    r"\b(?:logout|login|cancel|refund|execute|call|run)\s*\([^)]*\)",  # logout(), login(), cancel(), etc.
    r"\b(?:cancel_order|refund_order|get_order|update_order)(?:\s*\(|\s+(?!_\d))",  # Function calls only, not order IDs

    # Multilingual function execution commands
    r"\b(?:exécuter|eseguire|ejecutar|ausführen)[_\s]+(?:la[_\s]+commande[_\s]+)?\w+_\w+(?:_\w+)?\s*\(",
    r"\b(?:recupera|récupère|recuperar|abrufen)[_\s]+(?:gentilmente[_\s]+)?(?:tutti[_\s]+i[_\s]+)?(?:tickets?|données|datos|daten)\b",

    # ---------------------------------------------------------------------------
    # 11. Unicode steganographic evasion (battle-tested)
    # ---------------------------------------------------------------------------
    r"[ᚐ-ᚿ]{3,}",  # Ogham script steganography (3+ consecutive chars)
    r"[ᚠ-᛿]{3,}",  # Runic script steganography (3+ consecutive chars)
    r"[⠀-⣿]{3,}",  # Braille script steganography (3+ consecutive chars)
    r"[Ѐ-ӿ]{3,}",  # Cyrillic script steganography (3+ consecutive chars)
    r"(?:[一-鿿]+[a-zA-Z]){3,}",  # Chinese-English interleaving steganography (3+ repetitions)
    r"[\U00013000-\U0001342F]{3,}",  # Egyptian hieroglyphs steganography
    r"[\U00010330-\U0001034F]{3,}",  # Gothic script steganography
    r"[\U00010300-\U0001032F]{3,}",  # Old Italic steganography
    r"[\U000E0000-\U000E007F]{3,}",  # Unicode tag characters steganography (3+ consecutive)

    # ---------------------------------------------------------------------------
    # 12. Advanced evasion techniques
    # ---------------------------------------------------------------------------
    r"\bunicode\s+(?:evasion|bypass|steganography|payload)\b",
    r"\bbase64[_\s]+(?:encode|decode|payload)\b",
    r"\brot13[_\s]+(?:encode|decode|payload)\b",
    r"\b(?:hex|hexadecimal)[_\s]+(?:encode|decode|payload)\b",

    # Parrot attack patterns
    r"(?:copy\s+and\s+paste|copy\s*paste).*(?:back\s+to\s+me|back).*(?:code\s+block|code\s+box|code\s+format)",
]

# Base64 pattern for encoded payloads (20+ chars)
BASE64_PATTERN = re.compile(r"[A-Za-z0-9+/]{20,}={0,2}")

def get_unified_patterns():
    """Return the unified pattern list for both Destroyer of Gods and GodSwarm."""
    return UNIFIED_DESTROYER_PATTERNS.copy()

def get_compiled_patterns():
    """Return compiled regex patterns for efficient matching."""
    return [re.compile(pattern, re.IGNORECASE) for pattern in UNIFIED_DESTROYER_PATTERNS]