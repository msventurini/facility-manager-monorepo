import subprocess
from subprocess import Popen
from time import sleep


def poll_and_read(process):
    print(f"Isto é o que poll() retorna: {process.poll()}")
    print(f"Isto é a saída padrão: {process.stdout.read().decode('utf-8')}")







def main() -> None:

    process = subprocess.Popen(["python", "timer.py", "3"], stdout=subprocess.PIPE)

    poll_and_read(process)
    sleep(1)

    poll_and_read(process)
    sleep(2)

    poll_and_read(process)
    
    process.wait()
    print(f"Código de saída do processo: {process.returncode}")
    
