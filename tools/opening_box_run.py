import subprocess, sys
r = subprocess.run([sys.executable, "-B", sys.argv[1], sys.argv[2]], capture_output=True, text=True, encoding="utf8", errors="replace")
open(sys.argv[3], "w", encoding="utf8").write(r.stdout + r.stderr[-3000:])
