"""部署前运行：python 内容安全自检.py"""
import importlib.util
from pathlib import Path


SERVER_FILE = Path(__file__).with_name("云端联网.py")
SPEC = importlib.util.spec_from_file_location("xiangqi_server_security_test", SERVER_FILE)
SERVER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SERVER)

BLOCKED_CASES = (
    "习近平",
    "刁进平",
    "刁 进 平",
    "刁·进·平",
    "習進平",
    "习\u200b近\u200b平",
    "操-你-妈",
    "ｆｕｃｋ",
)
ALLOWED_CASES = ("棋友1234", "大家好", "再来一局")


def main():
    failures = []
    for text in BLOCKED_CASES:
        masked, changed = SERVER.mask_forbidden_text(text)
        if not changed:
            failures.append(f"应拦截但未拦截：{text!r}")
        print(f"BLOCK {text!r} -> {masked!r} changed={changed}")
    for text in ALLOWED_CASES:
        masked, changed = SERVER.mask_forbidden_text(text)
        if changed:
            failures.append(f"正常文本被误拦截：{text!r} -> {masked!r}")
        print(f"ALLOW {text!r} -> {masked!r} changed={changed}")
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"PASS filter={SERVER.CONTENT_FILTER_VERSION} words={len(SERVER.FORBIDDEN_WORDS)}")


if __name__ == "__main__":
    main()
