"""مولّد تلقائياً — مكتبة pathlib3x لـ APL.

مكتبة pathlib3x للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathlib3x، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHLIB3X_FUNCS = {
    "باثليب_3_كس_باثليب_3_كس_بور_بوسيكس_مسار": "pathlib3x.pathlib3x.PurePosixPath",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار": "pathlib3x.pathlib3x.PurePath",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_ألحق_سوفيكس": "pathlib3x.pathlib3x.PurePath.append_suffix",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_اس_بوسيكس": "pathlib3x.pathlib3x.PurePath.as_posix",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_اس_وري": "pathlib3x.pathlib3x.PurePath.as_uri",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_جوينباث": "pathlib3x.pathlib3x.PurePath.joinpath",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_ريبلاك_أجزاء": "pathlib3x.pathlib3x.PurePath.replace_parts",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_ريلاتيف_إلى": "pathlib3x.pathlib3x.PurePath.relative_to",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_طابق": "pathlib3x.pathlib3x.PurePath.match",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_هل_ابسولوت": "pathlib3x.pathlib3x.PurePath.is_absolute",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_هل_ريسيرفيد": "pathlib3x.pathlib3x.PurePath.is_reserved",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_هل_ريلاتيف_إلى": "pathlib3x.pathlib3x.PurePath.is_relative_to",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_هل_مسار_ينستانك": "pathlib3x.pathlib3x.PurePath.is_path_instance",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_ويث_اسم": "pathlib3x.pathlib3x.PurePath.with_name",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_ويث_ستيم": "pathlib3x.pathlib3x.PurePath.with_stem",
    "باثليب_3_كس_باثليب_3_كس_بور_مسار_ويث_سوفيكس": "pathlib3x.pathlib3x.PurePath.with_suffix",
    "باثليب_3_كس_باثليب_3_كس_بور_نوافذ_مسار": "pathlib3x.pathlib3x.PureWindowsPath",
    "باثليب_3_كس_باثليب_3_كس_بوسيكس_مسار": "pathlib3x.pathlib3x.PosixPath",
    "باثليب_3_كس_باثليب_3_كس_كلي_معلومات": "pathlib3x.pathlib3x_cli.info",
    "باثليب_3_كس_باثليب_3_كس_مسار": "pathlib3x.pathlib3x.Path",
    "باثليب_3_كس_باثليب_3_كس_مسار_ابسولوت": "pathlib3x.pathlib3x.Path.absolute",
    "باثليب_3_كس_باثليب_3_كس_مسار_افتح": "pathlib3x.pathlib3x.Path.open",
    "باثليب_3_كس_باثليب_3_كس_مسار_اقرأ_بايتات": "pathlib3x.pathlib3x.Path.read_bytes",
    "باثليب_3_كس_باثليب_3_كس_مسار_اقرأ_نص": "pathlib3x.pathlib3x.Path.read_text",
    "باثليب_3_كس_باثليب_3_كس_مسار_اكتب_بايتات": "pathlib3x.pathlib3x.Path.write_bytes",
    "باثليب_3_كس_باثليب_3_كس_مسار_اكتب_نص": "pathlib3x.pathlib3x.Path.write_text",
    "باثليب_3_كس_باثليب_3_كس_مسار_انسخ": "pathlib3x.pathlib3x.Path.copy",
    "باثليب_3_كس_باثليب_3_كس_مسار_انسخ_2": "pathlib3x.pathlib3x.Path.copy2",
    "باثليب_3_كس_باثليب_3_كس_مسار_تاوتش": "pathlib3x.pathlib3x.Path.touch",
    "باثليب_3_كس_باثليب_3_كس_مسار_تشمود": "pathlib3x.pathlib3x.Path.chmod",
    "باثليب_3_كس_باثليب_3_كس_مسار_جلوب": "pathlib3x.pathlib3x.Path.glob",
    "باثليب_3_كس_باثليب_3_كس_مسار_جمّع": "pathlib3x.pathlib3x.Path.group",
    "باثليب_3_كس_باثليب_3_كس_مسار_حالة": "pathlib3x.pathlib3x.Path.stat",
    "باثليب_3_كس_باثليب_3_كس_مسار_رجلوب": "pathlib3x.pathlib3x.Path.rglob",
    "باثليب_3_كس_باثليب_3_كس_مسار_رمتري": "pathlib3x.pathlib3x.Path.rmtree",
    "باثليب_3_كس_باثليب_3_كس_مسار_رمدير": "pathlib3x.pathlib3x.Path.rmdir",
    "باثليب_3_كس_باثليب_3_كس_مسار_ريبلاك": "pathlib3x.pathlib3x.Path.replace",
    "باثليب_3_كس_باثليب_3_كس_مسار_ريدلينك": "pathlib3x.pathlib3x.Path.readlink",
    "باثليب_3_كس_باثليب_3_كس_مسار_ريسولف": "pathlib3x.pathlib3x.Path.resolve",
    "باثليب_3_كس_باثليب_3_كس_مسار_رينام": "pathlib3x.pathlib3x.Path.rename",
    "باثليب_3_كس_باثليب_3_كس_مسار_ساميفيل": "pathlib3x.pathlib3x.Path.samefile",
    "باثليب_3_كس_باثليب_3_كس_مسار_سيملينك_إلى": "pathlib3x.pathlib3x.Path.symlink_to",
    "باثليب_3_كس_باثليب_3_كس_مسار_كوبيتري": "pathlib3x.pathlib3x.Path.copytree",
    "باثليب_3_كس_باثليب_3_كس_مسار_كوبيستات": "pathlib3x.pathlib3x.Path.copystat",
    "باثليب_3_كس_باثليب_3_كس_مسار_كوبيفيل": "pathlib3x.pathlib3x.Path.copyfile",
    "باثليب_3_كس_باثليب_3_كس_مسار_كوبيمود": "pathlib3x.pathlib3x.Path.copymode",
    "باثليب_3_كس_باثليب_3_كس_مسار_كود": "pathlib3x.pathlib3x.Path.cwd",
    "باثليب_3_كس_باثليب_3_كس_مسار_لتشمود": "pathlib3x.pathlib3x.Path.lchmod",
    "باثليب_3_كس_باثليب_3_كس_مسار_لستات": "pathlib3x.pathlib3x.Path.lstat",
    "باثليب_3_كس_باثليب_3_كس_مسار_مكدير": "pathlib3x.pathlib3x.Path.mkdir",
    "باثليب_3_كس_باثليب_3_كس_مسار_هاردلينك_إلى": "pathlib3x.pathlib3x.Path.hardlink_to",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_الأول_دخولاً": "pathlib3x.pathlib3x.Path.is_fifo",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_بلوك_ديفيك": "pathlib3x.pathlib3x.Path.is_block_device",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_حرف_ديفيك": "pathlib3x.pathlib3x.Path.is_char_device",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_دير": "pathlib3x.pathlib3x.Path.is_dir",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_سوكيت": "pathlib3x.pathlib3x.Path.is_socket",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_سيملينك": "pathlib3x.pathlib3x.Path.is_symlink",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_ماونت": "pathlib3x.pathlib3x.Path.is_mount",
    "باثليب_3_كس_باثليب_3_كس_مسار_هل_ملف": "pathlib3x.pathlib3x.Path.is_file",
    "باثليب_3_كس_باثليب_3_كس_مسار_هوم": "pathlib3x.pathlib3x.Path.home",
    "باثليب_3_كس_باثليب_3_كس_مسار_ونلينك": "pathlib3x.pathlib3x.Path.unlink",
    "باثليب_3_كس_باثليب_3_كس_مسار_ونير": "pathlib3x.pathlib3x.Path.owner",
    "باثليب_3_كس_باثليب_3_كس_مسار_يتيردير": "pathlib3x.pathlib3x.Path.iterdir",
    "باثليب_3_كس_باثليب_3_كس_مسار_يكسباندوسير": "pathlib3x.pathlib3x.Path.expanduser",
    "باثليب_3_كس_باثليب_3_كس_مسار_يكسيستس": "pathlib3x.pathlib3x.Path.exists",
    "باثليب_3_كس_باثليب_3_كس_نوافذ_مسار": "pathlib3x.pathlib3x.WindowsPath",
    "باثليب_3_كس_باثليب_3_كس_نوافذ_مسار_هل_ماونت": "pathlib3x.pathlib3x.WindowsPath.is_mount",
}

PATHLIB3X_CONSTS = {
    "باثليب_3_كس_باثليب_3_كس_EBADF": "pathlib3x.pathlib3x.EBADF",
    "باثليب_3_كس_باثليب_3_كس_ELOOP": "pathlib3x.pathlib3x.ELOOP",
    "باثليب_3_كس_باثليب_3_كس_ينوتدير": "pathlib3x.pathlib3x.ENOTDIR",
    "باثليب_3_كس_باثليب_3_كس_ينوينت": "pathlib3x.pathlib3x.ENOENT",
}

IMPORT_MODULES = ['pathlib3x', 'pathlib3x.pathlib3x', 'pathlib3x.pathlib3x_cli']
IMPORT_CHECK = r"(?<![\w.])(?:pathlib3x)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHLIB3X_HELP = [
    "# pathlib3x - مكتبة pathlib3x للغة APL",
]

_PATHLIB3X_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathlib3x_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHLIB3X_CONSTS:
        return PATHLIB3X_CONSTS[word]
    if word in PATHLIB3X_FUNCS:
        return PATHLIB3X_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHLIB3X_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHLIB3X_TOKEN.sub(_pathlib3x_replace, text)
