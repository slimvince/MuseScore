`compare_rn_wirbach_baroque.txt`, the lines that differ (before, then after):

```
--- before/compare_rn_wirbach_baroque.txt
+++ after/compare_rn_wirbach_baroque.txt
@@ -7 +7 @@
-  rn_agree:         74.5%  (9357/12563)
+  rn_agree:         61.2%  (7691/12563)   (exact only)
@@ -9,2 +9,2 @@
-    exact_match:    60.4%  (7591/12563)
-    partial_match:  14.1%  (1766/12563)   (root + degree case agree, label text differs)
+    exact_match:    61.2%  (7691/12563)
+    partial_match:  13.3%  (1666/12563)   (root + degree case agree, label text differs)
@@ -32,3 +32,3 @@
-  rn_agree:           72.5%  (5859120/8078400 ticks)
-    exact           :  52.9%  (4272720/8078400)
-    partial         :  19.6%  (1586400/8078400)
+  rn_agree:           53.5%  (4319760/8078400 ticks, exact only)
+    exact           :  53.5%  (4319760/8078400)
+    partial         :  19.1%  (1539360/8078400)
```

