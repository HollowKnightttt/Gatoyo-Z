from jnius import autoclass

neyye = autoclass('org.gatyo.z')
helper = neyye()
result = helper.someJavaMethod()
