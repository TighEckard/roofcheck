"""Statewide roof permit rules that override what a town page may say.

New Jersey: N.J.A.C. 5:23-2.7(c)1x (in force since 2018-03-05) makes repair or full replacement of the existing roof covering on a
DETACHED one- or two-family home "ordinary maintenance": no construction permit. Many town pages still list the older 25% limit or
"roofing" in general. Sheathing is not covered (DCA response 42 in the 2018 adoption), nor are townhouses or commercial buildings.
Checked 2026-12-27; the 2025 amendment to 2.7 only changed an electrical item.
Town facts in tools/cityfacts stay as the town wrote them (the permit counts are "what local pages say"); this rule is shown next to them.
"""
NJ_REG = "https://law.cornell.edu/regulations/new-jersey/N-J-A-C-5-23-2-7"
NJ_DCA = "https://www.nj.gov/dca/codes/alerts/pdfs/OM_MW_03052018.pdf"
NJ_ADOPT = "https://www.nj.gov/dca/codes/codreg/pdf_rule_adoptions/ord_maint_adopt_3_5_18.pdf"
NJ_SOLAR = "https://nj.gov/dca/codes/publications/pdf_ccc/Spring_2025_CCC.pdf"

_a = lambda u, t: f'<a href="{u}" rel="nofollow noopener">{t}</a>'

NOTE = {"NJ": "New Jersey's statewide code (N.J.A.C. 5:23-2.7) treats repairing or replacing the existing roof covering on a detached one- or two-family home as ordinary "
              "maintenance, so no construction permit is needed. Replacing roof sheathing, and work on other building types, is not covered."}

HTML = {"NJ": f"<b>New Jersey rule:</b> replacing the existing roof covering on a detached one- or two-family home is ordinary maintenance under the statewide code, so it needs no construction permit "
              f"({_a(NJ_REG, 'N.J.A.C. 5:23-2.7')}). New roof sheathing is not included ({_a(NJ_ADOPT, 'NJ DCA, 2018')}), and neither are townhouses, larger residential buildings or commercial roofs. "
              "Some town pages still show an older or broader rule, so confirm with the town before work starts."}
