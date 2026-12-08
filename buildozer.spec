[app]

title = Calculadora
package.name = calculadora
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1

# Versiones estables y compatibles entre si
requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow

# Descomenta estas dos lineas SOLO si calcu.png esta junto a main.py
# presplash.filename = %(source.dir)s/calcu.png
# icon.filename = %(source.dir)s/calcu.png

orientation = portrait
fullscreen = 0

# Configuracion de Android actualizada
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.debug_artifact = apk

# Configuracion de python-for-android
p4a.fork = kivy
p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
