"""
环境自检脚本 —— 在 VS Code 里运行, 或命令行 `python check_env.py`
逐项检查这门课需要的依赖是否齐全、版本是否匹配。
"""
import sys
import importlib
import os

OK, BAD, WARN = "[OK]  ", "[缺失]", "[警告]"

REQUIRED = {
    "numpy":        "1.26.4",
    "scipy":        "1.13.1",
    "pandas":       "2.2.3",
    "matplotlib":   "3.8.4",
    "sklearn":      "1.5.2",
    "tensorflow":   "2.15.1",
    "tabulate":     "0.9.0",
    "ipywidgets":   "8.1.5",
    "PIL":          "10.4.0",
    "h5py":         "3.11.0",
    "ipykernel":    "6.29.5",
}

def main():
    print("=" * 62)
    print(" 吴恩达 Machine Learning Specialization —— 环境自检")
    print("=" * 62)
    print(f"Python 版本 : {sys.version.split()[0]}")
    print(f"解释器路径 : {sys.executable}")
    print(f"当前工作目录: {os.getcwd()}")
    print("-" * 62)

    problems = []

    # 1. Python 版本
    major, minor = sys.version_info[:2]
    if (major, minor) == (3, 11):
        print(f"{OK} Python 3.11 —— 与 TensorFlow 2.15 完全匹配")
    elif (major, minor) >= (3, 13):
        print(f"{BAD} Python {major}.{minor} —— TensorFlow 不支持, 必须用 3.11")
        problems.append("Python 版本过高")
    else:
        print(f"{WARN} Python {major}.{minor} —— 建议 3.11")
        problems.append("Python 版本非 3.11")

    print("-" * 62)

    # 2. 依赖检查
    for mod, want in REQUIRED.items():
        try:
            m = importlib.import_module(mod)
            got = getattr(m, "__version__", "?")
            want_major = want.split(".")[0]
            got_major = str(got).split(".")[0]
            if got_major == want_major:
                print(f"{OK} {mod:<12} {got:<12} (期望 {want})")
            else:
                print(f"{WARN} {mod:<12} {got:<12} (期望 {want}) —— 主版本不符")
                problems.append(f"{mod} 版本不符")
        except ImportError:
            print(f"{BAD} {mod:<12} {'--':<12} (期望 {want})")
            problems.append(f"{mod} 未安装")

    print("-" * 62)

    # 3. numpy 2.x 专项(课程代码用了 np.Inf 等 1.x 别名)
    try:
        import numpy
        if int(numpy.__version__.split(".")[0]) >= 2:
            print(f"{BAD} numpy 是 2.x —— 作业里的 np.Inf 会直接报 AttributeError")
            print("      修复: pip install \"numpy==1.26.4\"")
            problems.append("numpy 版本过高")
    except ImportError:
        pass

    # 4. TensorFlow 实际能否加载(导入慢, 单独 try)
    try:
        import tensorflow as tf
        print(f"{OK} TensorFlow 可正常导入, 检测到 {len(tf.config.list_physical_devices())} 个设备")
        print("      (只有 CPU 也完全够用, 这门课不需要 GPU)")
    except Exception as e:
        print(f"{BAD} TensorFlow 导入失败: {type(e).__name__}: {e}")
        problems.append("TensorFlow 无法导入")

    print("=" * 62)
    if problems:
        print(f"发现 {len(problems)} 个问题: " + ", ".join(problems))
        print("请回到 requirements.txt 按版本重装。")
        return 1
    print("全部通过 —— 可以开始做作业了。")
    print("提示: 打开任一 *_Assignment.ipynb 或 C1_W*_*.ipynb,")
    print("      右上角内核选 Python 3.11, 然后先把最上面的 import 单元格跑通。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
