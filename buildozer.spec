[app]

title = Calculadora
package.name = calculadora
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1

# Versiones compatibles
requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow

# Icono y pantalla de carga con tu imagen calcu.png
presplash.filename = %(source.dir)s/calcu.png
icon.filename = %(source.dir)s/calcu.png

orientation = portrait
fullscreen = 0

# Configuracion de Android fijada a versiones estables
android.api = 34
android.minapi = 21
android.ndk = 25b
android.build_tools = 34.0.0
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True
android.debug_artifact = apk

# Rama estable de python-for-android (evita el bug de libthorvg)
p4a.fork = kivy
p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
