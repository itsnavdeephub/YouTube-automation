from generate_script import generate_script
from generate_voice import generate_voice
from generate_video import generate_video
from upload_youtube import upload

script = generate_script()

# 🔒 SAFETY FALLBACK
if not script or not script.strip():
    script = (
        "NO ONE BELIEVED IN HIM\n"
        "BUT HE KEPT GOING\n"
        "UNTIL SUCCESS SPOKE"
    )

# Save script
with open("script.txt", "w", encoding="utf-8") as f:
    f.write(script)

print("FINAL SCRIPT:\n", script)

generate_voice(script)
generate_video()
upload()


