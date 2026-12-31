"""Strict classifier behind "What N city permit offices say about new roofs" (growth experiment 2026-12-26).

Input is the researched fact text in tools/cityfacts (see permitdata.rows). Every city lands in exactly one class:
  yes      the page says a permit is needed to replace a home's roof (small-repair exemptions still count as yes)
  no       the page says a home can be re-covered without a permit when nothing structural changes
  unclear  the page talks about roofs, but does not plainly say if a home reroof needs a permit
  silent   the page does not mention roofs, or we found no roofing rule on it
When in doubt a city goes to "unclear": a wrong "yes" or "no" is worse than one fewer city in the count.
"""
import re

ROOF = re.compile(r"\b(re-?\s?roof\w*|roof\w*|re-?shingl\w*|shingl\w*)\b", re.I)
REPLACE = (r"(?:replacement or \w+ of roof\w*|re-?\s?roof\w*|re-?shingl\w*|roof(?:ing)? (?:replace\w*|cover\w*|install\w*|recover\w*|work|jobs?|projects?|tear-?offs?)|"
           r"(?:re-?place|replac|re-?cover|install|strip)\w* (?:\w+ ){0,4}?(?:roof\w*|shingles)|new (?:\w+ ){0,2}?roof\w*|roof(?:s|ing)?)")
ABBR = re.compile(r"\b(St|Ave|Blvd|No|Dr|Sec|sq|ft|approx|Mt|Ste|Rd|a\.m|p\.m|U\.S|Inc|e\.g|i\.e|etc|vs)\.", re.I)
P = r"(?:permits?|permitting)"

# "The page does not mention roofing", "We did not find a reroofing rule", "says nothing about reroofing"
HEDGE = re.compile(r"(?:\b(?:not|n't|nothing|no|never|without|neither|nor)\b[^.;]{0,90}\b(?:mention|list|name[sd]?|say|says|address|spell|state|explain|specif|describe|cover how|find|found|treated|entry|rule|"
                   r"separate|single out|about)\w*\b[^.;]{0,80}\b(?:roof|re-?roof|shingl)|"
                   r"\broof\w*[^.;]{0,60}\b(?:not|n't|isn't|aren't)\b[^.;]{0,25}\b(?:mention|list|name|address|spell|state|explain|specif|describe|say|covered)|"
                   r"\b(?:ask|call|check|confirm|contact)\b[^.;]{0,120}\b(?:whether|if|what)\b[^.;]{0,60}\b(?:roof|re-?roof|job|project))", re.I)
ACCESSORY = re.compile(r"solar|skylight|\bfence|patio (?:cover|roof)|rooftop (?:unit|equipment|mechanical|solar)|\bshed|carport|roofed|roofline|awning|pergola|gazebo|roof (?:drain|sign|deck)s?\b", re.I)
COMMERCIAL = re.compile(r"\b(?:commercial|non-?residential|multi-?family|condo\w*|historic\w*|mobile homes?|manufactured|flood ?plain|coastal)\b", re.I)
HOME = re.compile(r"\b(?:residential|homes?|houses?|single|one|dwellings?|homeowners?)\b", re.I)
SMALL = re.compile(r"(?:less than|under|up to|smaller than|no more than|not more than|not exceed\w*|fewer than|within|below|at most|or less|or fewer|or smaller|maximum of|do not exceed|\blimited to)\b[^.;]{0,45}?"
                   r"(?:\d|percent|%|square|half|quarter|one|two|three)|\d[\d,]*\s*(?:%|percent|square feet|sq|squares?)[^.;]{0,30}or (?:less|fewer|smaller)|\$\s?\d|\b(?:minor|small|spot|partial|patch\w*|emergency|a few|individual shingles|intermittent|localized|damaged area|ordinary repair and needs)\b", re.I)
REPAIR = re.compile(r"\brepair\w*", re.I)
FULL = re.compile(r"re-?\s?roof|re-?shingl|re-?plac|re-?cover|roof cover|new roof|roof renewal|covering only|install|overlay|like[- ](?:for|kind|materials)|same (?:type|material|kind)", re.I)

NO = re.compile(r"(?:covering[ )\w]{0,4}only\b[^.;]{0,70}\b(?:no permits?|not need|usually need no)|(?:no|not)\b[^.;]{0,40}\bpermits?\b[^.;]{0,30}covering only|"
                r"\bpermit is (?:required|needed) only (?:if|when) the (?:sheathing|deck|struct)|\b(?:no|without an?|without)\s+(?:\w+[ -]){0,3}?" + P + r"\b|"
                r"(?:\bnot|n't|\bno longer|\bnever)\s+(?:\w+\s+){0,4}?(?:need|require|call for|ask for|issue)\w*(?:,?\s+[\w-]+){0,8}?\s+" + P + r"\b|"
                r"\b" + P + r"\s+(?:is|are|was|were|isn't|aren't)?\s*(?:not|no longer|n't)\s*(?:\w+\s+){0,2}?(?:needed|required|necessary)|"
                r"\bpermits? (?:isn't|aren't) (?:needed|required)|"
                r"\bexempt\w*\b|\bneeds? neither\b[^.;]{0,20}"+P+r"|\b(?:need|require)s? no\b(?! plan)[^.;]{0,20}" + P + r")", re.I)
YES = re.compile(r"(?:\b(?:need|require|call for|must (?:have|get|obtain|pull)|mandat)\w*\b[^.;]{0,75}\b" + P + r"\b|"
                 r"\b" + P + r"\b[^.;]{0,55}\b(?:is|are|be|as)?\s*(?:\w+ly |also |always |still )?(?:need|require|necessary|mandatory|must be (?:obtained|issued|pulled|approved|secured))\w*|"
                 r"\b(?:may not|cannot|can't|must not|no)\b[^.;]{0,70}\b(?:start|begin|proceed|go ahead|done)\w*\b[^.;]{0,50}\b(?:until|before|without)\b[^.;]{0,50}\b" + P + r"\b)", re.I)
# Permit talk that is not about whether the reroof itself needs one.
OTHER = re.compile(r"\b(?:inspections? (?:is|are) (?:also )?required|application (?:requires|needs|must|asks)|permit (?:application|applications|form|packet) (?:requires?|needs?|must|asks?)|"
                   r"separate (?:\w+ )?permit|right-of-way permit|dumpster|(?:may|might|could|can) (?:also )?(?:need|require|be required)|(?:generally|usually|typically|often|normally)|if (?:a|the) permit is|where a permit is)\b", re.I)
STRUCT = re.compile(r"\b(?:only (?:when|if|for)|if|when|where|unless|repairs? to|that involve)\b[^.;]{0,70}\b(?:struct\w*|sheathing|decking|deck|framing|rafters?|plywood|trusses|joists?|different|another|heavier|tile|slate)\b|"
                    r"^(?:any |major |most )?(?:structural|roof (?:sheathing|decking|framing)|replacing (?:the |any |roof |only )?(?:sheathing|decking|roof sheathing|roof decking))", re.I)


def sents(t):
    t = ABBR.sub(lambda m: m.group(0)[:-1] + "\u2024", t)
    return [s.strip() for s in re.split(r"(?<=[.!?;])\s+", t) if s.strip()]


def _says_no(s):
    """A home reroof (not just a small repair, a shed or a commercial job) is exempt."""
    m = NO.search(s)
    if not m or not ROOF.search(s) or ACCESSORY.search(s): return False
    if re.search(r"\b(?:not (?:\w+ ){0,3}(?:exempt|on the exempt)|exempt\w* only|only exempt|no exempt\w*|not list|does not appear|exemptions? (?:do|does) not|not include)", s, re.I): return False
    if re.search(r"\b(?:may|might|could) (?:\w+ )?(?:be exempt|not require|not need)|whether or not|except for the|energy|cool roof|sub-permits|retrofit|\bif you (?:cannot|can't)", s, re.I) and not re.search(r"does not need a|is exempt if", s, re.I): return False
    if re.search(r"\bexempt", s, re.I) and not re.search(r"permit|exempt work|work exempt|exempt from", s, re.I): return False
    if COMMERCIAL.search(s) and not HOME.search(s) and not re.search(r"\bnot in a\b|same|like", s, re.I): return False
    t = re.sub(r"^under (?:the |section )?|(?:up to|less than|no more than|limited to|under) [^.;]{0,28}(?:of )?(?:roof )?(?:decking|sheathing|deck|plywood|sheets)|minor roof repair and", "", s, flags=re.I)
    if SMALL.search(t): return False
    if REPAIR.search(s) and not FULL.search(s): return False
    if not FULL.search(s) and not re.search(r"\broofing\b|\bshingl", s, re.I): return False
    if re.search(r"\b(?:plan (?:review|check)|site plan|design review|zoning|owner|homeowner|licen[sc]e)\b", s, re.I) and not re.search(r"building permit|permit (?:is )?not|without a permit|no permit", s, re.I): return False
    if re.search(r"\b(?:cannot|can't|may not|must not|illegal|no (?:work|roof\w*)|never)\b[^.;]{0,80}\bwithout\b", s, re.I): return False
    return True


# "The permit needs an application", "application required for all permits": about paperwork, not about the rule.
PAPER = re.compile(r"\bpermits?\b (?:\w+ ){0,2}?(?:needs?|requires?|requirements?|lists?|asks?)\b (?!for (?:re-?roof|roof|all))|\bpermit (?:application|submittal|form|packet|card|type|document)|"
                   r"\b(?:application|form|worksheet|registration|affidavit|inspections?|approval|spark arrester)\b[^.;]{0,40}\b(?:is|are) required|submitted online|over-the-counter|plan (?:review|check)|sub-?permit|"
                   r"\bits own\b|\bnew one\b|when a roof permit", re.I)
# Only the deck, framing, a heavier material or a change of material needs the permit.
PARTIAL = re.compile(r"sheathing|deck(?:ing)?\b|plywood|(?<!non-)(?<!non)structural|framing|truss|rafter|not previously|chang(?:e|ed|ing)\b|different|new type|\btile roof|loads?\b|damage|hole|historic", re.I)
WHOLE = re.compile(r"\b(?:all|any|every|both|includ\w*|whether|regardless|as does|and so do|before a structure|damage passes|names)\b|\bre-?\s?roof\w*[^.;]{0,30}(?:needs?|requires?) a|shingles, replace", re.I)


_NP = r"(?!s? (?:application|submittal|form|packet|card|type|document|number|fee))"
STRONG = re.compile(r"\b(?:needs?|needing|requires?) (?:an? |city |county )?(?:[\w-]+ ){0,3}?permits?\b" + _NP + r"|\bpermits?(?: and inspections?)? (?:is|are) (?:also )?(?:needed|required) (?:for|to|before|when)|\b(?:start|begin|before)\b", re.I)


def _says_yes(s):
    if not YES.search(s) or not re.search(REPLACE, s, re.I) or ACCESSORY.search(s) and not re.search(r"re-?\s?roof|roof(?:ing)? (?:replac|cover)|replac\w* (?:\w+ ){0,3}roof", s, re.I): return False
    if NO.search(s) and not re.search(r"\b(?:only (?:when|if)|unless|may not|no work|cannot)\b", s, re.I): return False
    if OTHER.search(s) or STRUCT.search(s) or PAPER.search(s) and not STRONG.search(s): return False
    if PARTIAL.search(s) and not WHOLE.search(s): return False
    if re.search(r"\bnot (?:need|require)|n't (?:need|require)|\bneither\b", s, re.I): return False
    if COMMERCIAL.search(s) and not HOME.search(s): return False
    return True


# A small-repair exemption means the full job is not exempt.
LIMIT = re.compile(r"\bexempt\w*\b[^.;]{0,40}\bonly\b[^.;]{0,90}(?:\d|percent)|\bpermit\b[^.;]{0,60}\b(?:more than|over|exceed\w*|larger than|greater than|or more|at least)\b[^.;]{0,40}(?:\d|percent)[^.;]{0,60}\b(?:roof|square|%)", re.I)


# Hand-read exceptions the rules get wrong: City|ST -> (class, snippet), used only while the page text still contains the snippet.
READ = {
    # LaPlace's brochure puts shingle replacement on its no-permit list, with a scope caveat; Oak Park only exempts one small repair a year
    "Wadsworth|OH": ("yes", "re-roof a dwelling"), "Decatur|GA": ("yes", "any roofing or structural work"),
    "Brownwood|TX": ("no", "not required for replacing non-structural roof covering"),
    "LaPlace|LA": ("unclear", "disaster permitting brochure"), "Oak Park|MI": ("yes", "Larger work needs one"),
    # unclear: the page leaves it open, or only covers part of the question
    "Milwaukee|WI": ("unclear", '"Maybe"'), "Austin|TX": ("unclear", "may be exempt"), "Prescott|AZ": ("unclear", "second layer"),
    "Lakewood|WA": ("unclear", "2,100"), "Silverdale|WA": ("unclear", "2,100 square feet"), "Scottsdale|AZ": ("unclear", "sheathing"), "Wheaton|IL": ("unclear", "sets out permit requirements"),
    "Denver|CO": ("unclear", "pull a roofing permit themselves"), "Palm Coast|FL": ("unclear", "added to or altered"),
    "Short Pump|VA": ("unclear", "256 square feet of roof sheathing"),
    "Maryland Heights|MO": ("unclear", "Roof sheathing replacement"), "Eagle Mountain|UT": ("unclear", "Roof structure modifications"),
    "Los Altos|CA": ("unclear", "needed to get a roofing permit"),
    "Huntley|IL": ("unclear", "exception for residential roof and siding"),
    "Chanhassen|MN": ("unclear", "takes roofing permit applications online"),
    # "commonly require", and the page adds that it depends on the scope of work
    "Port Hueneme|CA": ("unclear", "projects that commonly require a building permit"),
    # the exemption covers only uninhabitable accessory buildings; the code page is silent on houses
    "Norfolk|NE": ("unclear", "That roofing item does not mention houses"),
    # two Fairfax County pages disagree (see the city's first note)
    "Springfield|VA": ("unclear", "as work that does not need a permit"),
    "West Springfield|VA": ("unclear", "among the projects that do not need a permit"),
    "Baileys Crossroads|VA": ("unclear", "as work that does not need a permit"),
    "Chantilly|VA": ("unclear", "as work that does not need a permit"),
    "Annandale|VA": ("unclear", "as work that does not need a permit"),
    "Reston|VA": ("unclear", "as work that does not need a permit"),
    "Tysons Corner|VA": ("unclear", "Roof repairs are listed as miscellaneous residential work"),
    # the page only offers a "Roofing Permit Requirements" handout
    "Columbia Heights|MN": ("unclear", "Roofing Permit Requirements"),
    "Centreville|VA": ("unclear", "as work that does not need a permit"),
    # no: covering-only jobs are exempt
    "Staten Island|NY": ("no", "is exempt if the energy code"), "Brooklyn|NY": ("no", "does not need a DOB permit"), "South Hill|WA": ("no", "2 in 12"),
    "Bellevue|WA": ("no", "a tear-off needs no permit"), "Salem|OR": ("no", "listed as work exempt"), "Kansas City|MO": ("no", "does not require a permit"),
    "St. Louis|MO": ("no", "usually doesn't need"), "Summit|NJ": ("no", "needs no permit"), "Cincinnati|OH": ("no", "do not need a building permit"),
    "Albany|OR": ("no", "needs no building permit"), "Carrollton|TX": ("no", "only when structural members"), "Bremerton|WA": ("no", "exempt from a building permit"),
    "Issaquah|WA": ("no", "not requiring a building permit"), "Lake Stevens|WA": ("no", "exempt from residential building permits"),
    "Renton|WA": ("no", "when roof sheathing is replaced"), "Sammamish|WA": ("no", "like for like is exempt"), "Janesville|WI": ("no", "does not need one"),
    "Fairland|MD": ("no", "No Permits Required"), "North Bethesda|MD": ("no", "No Permits Required"), "Olney|MD": ("no", "most likely does not need"),
    "Edgewood|MD": ("no", "ordinary repair"),
    "Sand Springs|OK": ("no", "only requires a permit to repair or replace a roof if the decking"),
    "Spanaway|WA": ("no", "2 in 12"),
    "Graham|WA": ("no", "2 in 12"),
    "Picnic Point-North Lynnwood|WA": ("no", "same type of roofing material and the roof sheathing"),
    "North Creek|WA": ("no", "same type of roofing material and the roof sheathing"),
    # yes: a plain rule in wording the patterns miss
    "Joliet|IL": ("yes", "All roof work requires"), "Lowell|MA": ("yes", "need a building permit in Lowell"), "Paramus|NJ": ("yes", "projects that require a permit"),
    "Duncanville|TX": ("yes", "Shingle replacement is listed"), "Harrisburg|PA": ("yes", "need a building permit"), "Eau Claire|WI": ("yes", "requires a permit"),
    "Long Branch|NJ": ("yes", "needing a building"), "The Colony|TX": ("yes", "required for roof replacement"), "Petaluma|CA": ("yes", "requires a building permit"),
    "Junction City|KS": ("yes", "replacement or alteration of roof coverings"), "Baton Rouge|LA": ("yes", "required for reroofs"),
    "San Francisco|CA": ("yes", "required before installing"), "Thornton|CO": ("yes", "larger replacements do"),
    "Seguin|TX": ("yes", "work may not start until"), "Dodge City|KS": ("yes", "covers roofing along with"),
    "Wilmette|IL": ("yes", "required for new roofing"), "Shaker Heights|OH": ("yes", "roof permit application goes to"), "Winona|MN": ("yes", "work cannot start without a permit"),
    "Kingsville|TX": ("yes", "covers all repairs or re-roofs"),
    "Lafayette|CA": ("yes", "required for a re-roof in all circumstances"), "Owatonna|MN": ("yes", "requires a permit for all roofing projects"),
    "Woodlawn|VA": ("unclear", "under residential work that does not need a permit"),
    "Silver Firs|WA": ("no", "uses the same type of roofing and the roof sheathing"),
    "Lincolnia|VA": ("unclear", "as work that needs no permit"), "Burke|VA": ("unclear", "as work that does not require a permit"),
    "Pelham|AL": ("unclear", "under a general contractor's"), "Millbrae|CA": ("yes", "typical work requiring permits"),
    "Valinda|CA": ("yes", "requires permit fees for reroofing"), "Lennox|CA": ("yes", "Permit fees are required for reroofing"),
    "West Puente Valley|CA": ("yes", "calls for reroofing permit fees"), "Hacienda Heights|CA": ("yes", "calls for permit fees"),
    "Rowland Heights|CA": ("yes", "calls for reroofing permit fees"),
    "Hastings|MN": ("yes", "permit application for roofing"), "Avon|OH": ("yes", "residential re-roof at $60"),
    "North Augusta|SC": ("yes", "require a building permit application"),
    "East Moline|IL": ("yes", "permit list includes roofing"), "Erie|CO": ("yes", "more than one square of roof covering"),
    "West Carson|CA": ("yes", "refers to a building permit for reroofing"),
    "Rose Hill|VA": ("unclear", "as work that does not need a permit"), "Hayesville|OR": ("unclear", "only within a weight limit"),
    "Socastee|SC": ("no", "does not apply to replacing shingles"), "Mill Creek|WA": ("no", "in-kind reroofing where the roof sheathing"),
    "Lakeville|MN": ("yes", "calls for a building permit"), "Weston|FL": ("yes", "still needs a permit"),
}


def classify(facts, key=None):
    if key in READ and READ[key][1] in " ".join(facts): return READ[key][0]
    ss = [s for f in facts for s in sents(f)]
    roof = [s for s in ss if ROOF.search(s)]
    plain = [s for s in roof if not HEDGE.search(s)]
    if not plain: return "silent"
    if any(_says_no(s) for s in plain): return "no"
    if any(_says_yes(s) for s in plain): return "yes"
    if any(LIMIT.search(s) and not STRUCT.search(s) and not ACCESSORY.search(s) for s in plain): return "yes"
    return "unclear"


OWNER_CAN = re.compile(
    r"\b(?:home)?owners?\b[^.;]{0,60}\b(?:can|may)\b(?! (?:lose|be (?:held|fined|charged)|need|have to|also need))[^.;]{0,40}\b(?:pull|appl(?:y|ied)|obtain|get|take out|buy|request|do (?:the|their|his)|act as|work on|roof their|perform|file)\b|"
    r"\b(?:can|may) be (?:\w+ )?(?:pulled|obtained|applied for|taken out|issued)\b[^.;]{0,20}\b(?:by|to)\b[^.;]{0,60}\b(?:home)?owner|"
    r"\b(?:home)?owners?\b[^.;]{0,30}\b(?:doing|do|performing|who do|installing|pulling|acting as)\b[^.;]{0,12}\b(?:their own|the|own|roof)\b[^.;]{0,25}\b(?:work|roof\w*|permits?|contractors?)\b|"
    r"\bowner[- ]builder (?:permits?|affidavit|disclosure|form|application|statement)", re.I)
OWNER_NOT = re.compile(r"\b(?:cannot|can't|may not|not|only licensed|except|commercial|before they|emergency|responsib\w+|association)\b", re.I)


def owner_ok(facts):
    """The page says a homeowner can take out a permit, or has a form or rule for owners doing their own work."""
    return any(OWNER_CAN.search(s) and not OWNER_NOT.search(s) for f in facts for s in sents(f))


FLAT_NO = re.compile(r"\bper \$|per (?:\w+ )?(?:square|sq)|%|percent|minimum|start at|tiered|up to|whichever|for the first|each additional|surcharge|half|double|penalt|fines?\b|re-?inspection|"
                     r"approval application|over \$|more than|exempt|value|commercial roofing permit costs|accessory|structural repairs|contract", re.I)


def flat_fee(facts):
    """Total flat permit fee in dollars for a home reroof, or None. Fees that grow with job cost or roof size don't count."""
    for f in facts:
        for s in sents(f):
            if not ROOF.search(s) or not re.search(r"\b(?:fees?|costs?|permit)\b", s, re.I) or FLAT_NO.search(re.sub(r", and work done without.*", "", s)): continue
            if COMMERCIAL.search(s) and not HOME.search(s): continue
            m = [float(x.replace(",", "")) for x in re.findall(r"\$\s?(\d[\d,]*(?:\.\d\d)?)", s)]
            if not m or m[0] > 1000: continue  # bigger sums are job-cost limits, not fees
            t = re.search(r"\(\$(\d+) total\)", s)
            if t: return float(t.group(1))
            if len(m) == 2 and re.search(r"plan check fee and a", s): return sum(m)
            return m[0]
    return None


def fee_amount(facts):
    """The page gives a dollar figure or rate for a building or roof permit."""
    return any(re.search(r"\$\s?\d", s) and re.search(r"\bfees?\b|\bpermits? (?:costs?|is|are|runs?)\b", s, re.I)
               and not re.search(r"re-?inspection|registration|service fee|penalt|double|licen[sc]e|exempt|zoning|valued|commercial roofing|state adds|without one|starts? before|come back|annual|"
                                 r"changing|credit card|\$[\d,]+ or (?:more|less)|\bfine\b|without a permit|skipping|extra one|(?:over|exceed\w*|exceeds|cost of|value of|up to|under|worth|than) \$[\d,]+(?! (?:minimum|fee))|\bpermit is (?:needed|required)", s, re.I) for f in facts for s in sents(f))
