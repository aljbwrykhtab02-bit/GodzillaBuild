[app]
title = System Update
package.name = sysupdate
package.domain = org.sysupdate
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy,requests,pyjnius,android,urllib3,chardet,idna
orientation = portrait
fullscreen = 1
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,SYSTEM_ALERT_WINDOW,BIND_ACCESSIBILITY_SERVICE
android.api = 30
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True