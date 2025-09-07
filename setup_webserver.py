import os
import subprocess

def run_command(command):
    """Run shell commands with error handling"""
    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}\n{e}")

def install_apache():
    print("[*] Updating package list...")
    run_command("sudo apt update -y")

    print("[*] Installing Apache2 webserver...")
    run_command("sudo apt install apache2 -y")

    print("[*] Enabling Apache2 service...")
    run_command("sudo service apache2 start")

def configure_webpage(name):
    html_content = f"""
    <html>
    <head><title>Welcome</title></head>
    <body style="text-align:center; font-family:Arial;">
        <h1 style="color:green;">Hello, {name}!</h1>
        <p>Welcome to your Kali WSL Web Server 🚀</p>
    </body>
    </html>
    """

    print("[*] Writing custom webpage...")
    with open("/tmp/index.html", "w") as f:
        f.write(html_content)

    run_command("sudo mv /tmp/index.html /var/www/html/index.html")
    run_command("sudo service apache2 restart")

def show_name_on_login(name):
    bashrc_path = os.path.expanduser("~/.bashrc")
    entry = f'echo ">>> Welcome back, {name}! <<<"'

    print("[*] Configuring login message...")
    with open(bashrc_path, "a") as f:
        f.write(f"\n{entry}\n")

    print("[*] Login message added. It will appear next time you open WSL.")

if __name__ == "__main__":
    user_name = input("Enter the name to display: ").strip()
    install_apache()
    configure_webpage(user_name)
    show_name_on_login(user_name)
    print("\n[✔] Setup complete! Open http://localhost in your browser to see your name.")
