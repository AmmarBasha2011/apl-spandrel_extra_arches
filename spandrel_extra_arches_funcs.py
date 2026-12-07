"""مولّد تلقائياً — مكتبة spandrel_extra_arches لـ APL.

مكتبة spandrel_extra_arches للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spandrel_extra_arches، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPANDREL_EXTRA_ARCHES_FUNCS = {
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_DD_كولور_DD_كولور_ارتش": "spandrel_extra_arches.architectures.DDColor.DDColorArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_DD_كولور_DD_كولور_ارتش_حمّل": "spandrel_extra_arches.architectures.DDColor.DDColorArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_MAT_MAT_ارتش": "spandrel_extra_arches.architectures.MAT.MATArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_MAT_MAT_ارتش_حمّل": "spandrel_extra_arches.architectures.MAT.MATArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_MIR_نيت_2_MIR_نيت_2_ارتش": "spandrel_extra_arches.architectures.MIRNet2.MIRNet2Arch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_MIR_نيت_2_MIR_نيت_2_ارتش_حمّل": "spandrel_extra_arches.architectures.MIRNet2.MIRNet2Arch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_MPR_نيت_MPR_نيت_ارتش": "spandrel_extra_arches.architectures.MPRNet.MPRNetArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_MPR_نيت_MPR_نيت_ارتش_حمّل": "spandrel_extra_arches.architectures.MPRNet.MPRNetArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_M_3_S_نيت_M_3_S_نيت_ارتش": "spandrel_extra_arches.architectures.M3SNet.M3SNetArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_M_3_S_نيت_M_3_S_نيت_ارتش_حمّل": "spandrel_extra_arches.architectures.M3SNet.M3SNetArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_SR_فورمير_SR_فورمير_ارتش": "spandrel_extra_arches.architectures.SRFormer.SRFormerArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_SR_فورمير_SR_فورمير_ارتش_حمّل": "spandrel_extra_arches.architectures.SRFormer.SRFormerArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_ادا_كود_ادا_كود_ارتش": "spandrel_extra_arches.architectures.AdaCode.AdaCodeArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_ادا_كود_ادا_كود_ارتش_حمّل": "spandrel_extra_arches.architectures.AdaCode.AdaCodeArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_ريستورمير_ريستورمير_ارتش": "spandrel_extra_arches.architectures.Restormer.RestormerArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_ريستورمير_ريستورمير_ارتش_حمّل": "spandrel_extra_arches.architectures.Restormer.RestormerArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_في_ما_SR_في_ما_SR_ارتش": "spandrel_extra_arches.architectures.FeMaSR.FeMaSRArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_في_ما_SR_في_ما_SR_ارتش_حمّل": "spandrel_extra_arches.architectures.FeMaSR.FeMaSRArch.load",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_كود_فورمير_كود_فورمير_ارتش": "spandrel_extra_arches.architectures.CodeFormer.CodeFormerArch",
    "سباندريل_يكسترا_ارتشيس_ارتشيتيكتوريس_كود_فورمير_كود_فورمير_ارتش_حمّل": "spandrel_extra_arches.architectures.CodeFormer.CodeFormerArch.load",
}

SPANDREL_EXTRA_ARCHES_CONSTS = {
}

IMPORT_MODULES = ['spandrel_extra_arches', 'spandrel_extra_arches.architectures.AdaCode', 'spandrel_extra_arches.architectures.CodeFormer', 'spandrel_extra_arches.architectures.DDColor', 'spandrel_extra_arches.architectures.FeMaSR', 'spandrel_extra_arches.architectures.M3SNet', 'spandrel_extra_arches.architectures.MAT', 'spandrel_extra_arches.architectures.MIRNet2', 'spandrel_extra_arches.architectures.MPRNet', 'spandrel_extra_arches.architectures.Restormer', 'spandrel_extra_arches.architectures.SRFormer']
IMPORT_CHECK = r"(?<![\w.])(?:spandrel_extra_arches)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPANDREL_EXTRA_ARCHES_HELP = [
    "# spandrel_extra_arches - مكتبة spandrel_extra_arches للغة APL",
]

_SPANDREL_EXTRA_ARCHES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spandrel_extra_arches_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPANDREL_EXTRA_ARCHES_CONSTS:
        return SPANDREL_EXTRA_ARCHES_CONSTS[word]
    if word in SPANDREL_EXTRA_ARCHES_FUNCS:
        return SPANDREL_EXTRA_ARCHES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPANDREL_EXTRA_ARCHES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPANDREL_EXTRA_ARCHES_TOKEN.sub(_spandrel_extra_arches_replace, text)
