import subprocess
import sys

def check_command(args, label):
    try:
        result = subprocess.run(
            args, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            text=True, 
            check=True
        )
        version = result.stdout.strip() or result.stderr.strip()
        first_line = version.split('\n')[0]
        print(f" [✓] {label:12} : {first_line}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print(f" [✗] {label:12} : 未安装或未配置环境变量")
        return False

if __name__ == '__main__':
    print("=" * 55)
    print("           GIS全栈开发环境一键自检工具           ")
    print("=" * 55)
    
    check_command(["node", "-v"], "Node.js")
    check_command(["pnpm", "-v"], "pnpm")
    check_command(["python", "--version"], "Python")
    check_command(["java", "-version"], "Java")
    check_command(["mvn", "-v"], "Maven")
    check_command(["git", "--version"], "Git")
    check_command(["docker", "--version"], "Docker")
    
    print("=" * 55)
    print("  自检完成！请截图此输出插入到实验报告中。")
    print("=" * 55)