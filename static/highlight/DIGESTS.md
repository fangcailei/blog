## Subresource Integrity

If you are loading Highlight.js via CDN you may wish to use [Subresource Integrity](https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity) to guarantee that you are using a legimitate build of the library.

To do this you simply need to add the `integrity` attribute for each JavaScript file you download via CDN. These digests are used by the browser to confirm the files downloaded have not been modified.

```html
<script
  src="//cdnjs.cloudflare.com/ajax/libs/highlight.js/11.13.0/highlight.min.js"
  integrity="sha384-HPDiZH3VH3/PC7ILEZLYVpupapTovxY3IbXZXm0exUn0ZzPiwkY98PIkNEJ84S38"></script>
<!-- including any other grammars you might need to load -->
<script
  src="//cdnjs.cloudflare.com/ajax/libs/highlight.js/11.13.0/languages/go.min.js"
  integrity="sha384-irMI6vxZ9Jnehy1YUhk6t4cyDOjhR9ldTf3CrHlFG4du3Ej5aHi6O7znYf11Y3EW"></script>
```

The full list of digests for every file can be found below.

### Digests

```
sha384-ER8HgiSJoTGH+9XH0RtscJ3OO1eD/pvbhsmfItPjlgHCoWQASFhK8/FP1NveQVPY /es/languages/bash.js
sha384-w9dvFZonvmbhwkoF901m6k2FVY0p9BKugqBzKZHOQD37951jRrXGTiiclYenOnF9 /es/languages/bash.min.js
sha384-DROw5mainqWPXmtpVBqphDX65zu0pczzLczORSFGiU4fFXWVjwr1QEeMAvb6kBqL /es/languages/c.js
sha384-u8yK+woaqVONuEk0Aj3dNE8rt7e56+ry7KE0pt53wErPNUMX8h+/d91vLV4ljjTB /es/languages/c.min.js
sha384-ucygfT7SwQLhGb7VAZ600UyYzvpW0YMG682UddtKMV0c4CasVqAFf722+JL1QSb6 /es/languages/cpp.js
sha384-vUlw/ncVkRVh5WhHLZ5pcrKP2d2wqlY1dH1qT9zuTgj5KFiVVkTig7XddN+EeBI3 /es/languages/cpp.min.js
sha384-DlDjkEIqb6HhbODglaRjH5lg6eZfDiQ0y6QjG8l3cRUoQyGt7NNLEidxATmCgkWp /es/languages/csharp.js
sha384-EC2Cy3Ru12t60YJbz6M2zfNPqp5kuXeY5RP+T0WqF0fima1WGMFw28UOLB4PhW0c /es/languages/csharp.min.js
sha384-aockoHQqQRij7WZ7i7K2Sl/A9YtBP0MQgbKoAOM3G55MadODBfsVB2T3hRpWenTe /es/languages/css.js
sha384-Ivq3RzhvR8XUCMX4vJHOHYCrH9hZLcZg8xy9XQsWKtLNOw6QNtrRPdW+6MlnUwQJ /es/languages/css.min.js
sha384-JCTLc3Hh6xB+PYXXBo+p2jwebP7Ch74TUIE+gh+SjRHPBN93sxC2ZrZ39eJooWql /es/languages/diff.js
sha384-Ld5awyMM6rkfB2JNMwue2kLthKTst3xG+f+7lbZSjbqZLUAB2+tfFVKGMNLUMoQu /es/languages/diff.min.js
sha384-/pqFADbpNQajw0Chr5/WJ7BzLQAQC80M+8voQOtxsNlt6bR3/Cxn30MVrn2H/AOg /es/languages/go.js
sha384-1Y3KIYtrmC+PF9VvtX5v+xHHECQmsyQQy8zgkeCizqV3e2091rzHWOH5772GFQGv /es/languages/go.min.js
sha384-3483mtLzVKepB5xt1v5cyfHAw8hbjHql80Yp6fFu5R+Pa2NTku1Fh4yqBdN7utk+ /es/languages/graphql.js
sha384-0u5h6U72borpM7rH5DajJRcCtZOhJMWGjIslTAzwsDnJgqzXStHbA62sblPC3q72 /es/languages/graphql.min.js
sha384-HzzMnsaQ987zIydmGgzZch1qIl9PjY8KNLN80ED6DVoRmvE82xqaVEc/SgRd2VxM /es/languages/ini.js
sha384-VYQNr/F/63N1Iz6txYVwkJVTSKVB3Ip6VMaKQzya2CtFLxTAM7Zrq43r6G5PAJOT /es/languages/ini.min.js
sha384-y67gQZNROLMqAY7wGaEUbwiGVeYERZ+xRzZynUFZK11jjhsxHUF1ncWvObB9BNta /es/languages/java.js
sha384-TgZvyf3Ly7kD6f1j0BLos93gIY3qk4QMGvdeQTeJACwgS8DmLpEi7VuM5VPySmKJ /es/languages/java.min.js
sha384-qAhk3AnSQKIjyQgHyaAho4I+XSB/gk0uHzy/4KMHuZBXuMGmnoCN4IxFRFwvYAXi /es/languages/javascript.js
sha384-r/qvxEqPBE2nqCkAAanqdTiQ5emO0K1WFKTmYxJnisVedR0UKL2vzE1m6I8sCjV+ /es/languages/javascript.min.js
sha384-XaR6MyX36wH0UJ6hvy5CX+QYzIDsP1AGFh1L14z0Y7+PMGISUtmUKWsecn9cRIt8 /es/languages/json.js
sha384-us2zfJx3o5hleAtTkpx8ilkxqycrLWXQs9mOCGxMPo3HibIbpbRzAd9SWn0amv4M /es/languages/json.min.js
sha384-deX/+QJ5hOgzLE5v+ex/1hOCH1kCj6i4ZSk+/kwbvF0FmDY1RGCMIdcg1ukMzzSW /es/languages/kotlin.js
sha384-6kky2XlaVCLXIsPQ/b/MRLCCIEM3wlxKKq1Pab0NRTHjZwTsA/B/JPL4yxtZgmtr /es/languages/kotlin.min.js
sha384-quzuSbjL8F8YQf43sSFyp73kzi/ZKRUnB9DYB4wOrNsW6Wii+RGodFx7xUbQGs8s /es/languages/less.js
sha384-duVhv++nJhCZnMgJ5IUEUxTrP69BcXJo7y2gGDGBJQJgElIuYHCiA5jpq7LdSniy /es/languages/less.min.js
sha384-iLncQKl2w/P22BXWDpqtTuZGISjYOsPtjhaNDS/aGGORLuyFJ/lT1UHfkfUHg+qI /es/languages/lua.js
sha384-xQsAzDJmbENJVLGQSWVp8IecGfB6IERhzzxLVF9rU5s+BW8THBp29ieyihBZz13p /es/languages/lua.min.js
sha384-NXnn3d4ZwUSeTMdM2vu40Da4NFB4bhKpwALWwwskecu/wzHg2pG0v78DslHpgdDC /es/languages/makefile.js
sha384-/nTuiv0F+WXmmHw87n+0oWnhN9OF+peb6srhJZtt74wP7IaA9ogFIF/QGg+3BBsS /es/languages/makefile.min.js
sha384-hgMj0swdssnibIqLB/21+DowchrNOjFbv+EDhZFHaEZzQc7Elw0quKWYyfwD9PiH /es/languages/markdown.js
sha384-RyGgNKp0+nt1UnDgMxRVYXOGHw4qQR6diwpCa4wzI1+F06PdRWXDES0biA9Im96d /es/languages/markdown.min.js
sha384-sGnoEbhPFbrbSIjonoj1uDXSjrhhZeJgXl739KUTMcDXNmYdAcrgcxddY9J+5qUw /es/languages/objectivec.js
sha384-cOOEQLbIBWAm0S86LcVkmCcA3/mUv7As/PNgFwclUkurHqVQ0yxNLucFikFMad5Z /es/languages/objectivec.min.js
sha384-tKGEqGCDZ5CwADmaoA+V5UA4YEO9b8PqaCb4YuZYhTIxwzsMgObJQfhfpjcT5aiY /es/languages/perl.js
sha384-kcb9TzLPgXYkobuJ6ptaIEv97Par3YrUj6unxTFUu+n5lq6fFGZajL0SeVEyen9Y /es/languages/perl.min.js
sha384-YboBPVrbwC/vfyj/liDDEMrxuCY2pzrfpWN9TlaCiXSeroJUOSe9VCWmgIGgZA39 /es/languages/php.js
sha384-fNcLtvqPqCaz86lcMyV9DZgb3KH3uIQuWNNo6jDzLyX1i0kPFbZ+k05vDOl2wOEm /es/languages/php.min.js
sha384-FwiQqr/71CBsvAJ4Si6zraM5o73O44IaJr5B0ZDue4XFreaiKEhAkKNbCsXZurP8 /es/languages/php-template.js
sha384-mk4yCKlz1K7UzFwjfbYYj8gNG3QbJNumng3gcwdrGIw14SAdARbwOsNUHQlnuwDN /es/languages/php-template.min.js
sha384-r1cQyPqxGhEoiw0W/zAdPyGxmItQNIHYecAjyx8bWFmLIP40a6kedMJ+6+rBJA+4 /es/languages/plaintext.js
sha384-uKkgN6ON28kpUF7Ts37ox15oIiUX0Gz6pZcjgM0EL4G2Hsnag4nM0GpVRMzJfYN2 /es/languages/plaintext.min.js
sha384-RRfbEjlIqFbUn8uPua9o2rwJ5L/sgOHK3XYlR+LPtSEKAekeAB8AnDM14/ZaIGSY /es/languages/python.js
sha384-7gEH3bSOtiTIYhEOzenuv+srgGfq4ma1C2ZsZCmh+GCuLRIWWKmGOsgHv4UUOfMh /es/languages/python.min.js
sha384-NBRgP5AEMQIqSLATBUYzsjXo1+M0K/3L2svFCqNZTrIou80+3pLKSoKtqSZH+5aF /es/languages/python-repl.js
sha384-6R06LDPvnyIqlLaNfw3sVO3T7ruBF5TZlhuTyLHZUBO1FZuBNTy6AYmfeK3zFCWA /es/languages/python-repl.min.js
sha384-EDY6Uaay1ouog2AMLBo8fzl17yZdRUE3m0gXXCEAclCZGCcJi+/z/cO4qaLFNsRh /es/languages/r.js
sha384-uRzWU8c503yaiFODvh9udtdnlzsmyVgpbs4aDE28Bn+6/brErL/u5U/x6lTG2QBS /es/languages/r.min.js
sha384-3Rf5BwWUtF7sbXtPbhckhg4AI1sJR9wIQZRX1gNNDeJd9e4Vs9BVV2Kb8spfDnNI /es/languages/ruby.js
sha384-5OeejuQU+xigoDdeaqVgJL6gvXnEDIqlbMxow4QIizGj8cwofuG1ZDne2/LdLsK3 /es/languages/ruby.min.js
sha384-mr32mXMqNGHBamocYphHpjjB6np7KH8ig1uFDQsSrbkXo4sYwitOW0O+yuLDEk+Y /es/languages/rust.js
sha384-qD5Q7FVqfbGUQWShJjsaV8HJlAe30GWctrpex+3566ECIAZssVz9bx313/i/PZCk /es/languages/rust.min.js
sha384-24FrdkP4Z/nAWLBsojEyAtLEap79hrzDVNwn784xs2jYcPa5w4ptOJ1rQ7H8buVa /es/languages/scss.js
sha384-rIw20Kyk5Weudomk4p1zsBtD+XyUEbghJG9Yuy6hpNiJ1AXpnc6rRK7Vh1wNztYy /es/languages/scss.min.js
sha384-ac0NERBI9WHH0nB9XqiNJ1vjOC6q9yCqLVIr7mK62mZu4vECHXagoAKZDzv9A3Kj /es/languages/shell.js
sha384-CmPLqe3WGBinWAl/8Bx3CJzgKLbCMjqgS4miDZTfOrEvJ0lFgV/yzPRZNf98QMK6 /es/languages/shell.min.js
sha384-Gh1VIjD+I91zfkNwviYW5tCcA0fE/kVDCn9qabNBciP/N6vt27mgHXjc+xOsHTF9 /es/languages/sql.js
sha384-sHuiDjKJYc0IMHPRzr3GITFocIh2K0eP/Wx5f2CIV4FHxpiq5iiK14VmukUp0ETI /es/languages/sql.min.js
sha384-6//bxZypIISSVslxOj6GCwWIc1aNmMbVkKzP5+FbbjA8Txn6jBwlhBzyG0fV8HoI /es/languages/swift.js
sha384-mSDSvc7pTMS03aPq1RBz2f0Ay50TB6KxvSStPAOFqmqLmrDrNowr9rkRI5QrYMZC /es/languages/swift.min.js
sha384-SUlNwIXPsDpvKnFQWfaHFU8RpYbDDPqdwfyKmeIapuX8iFcb7KHvbIkx0wbwjTOS /es/languages/typescript.js
sha384-nOigcYWnJvjkSI6vBeGJ15dDciZAtJCrh2blQUAo5aSGbe7bSV+2JgvZIpJQxhzw /es/languages/typescript.min.js
sha384-bSB+cwH8sU8BXUnUl72XgJzxWGK2qeXHrAe529DOSkph6DzOE9q1aqOUH/UvzTld /es/languages/vbnet.js
sha384-owlz2MOFH7fUbDxMBOmIOP293DvSDud5XmA1My2PVzDpoOAnNeDUxzKSuK2DuxtC /es/languages/vbnet.min.js
sha384-JzwZ+M7jBAaxS4XL2eL8VJRBWWcyDhjYkVdxDd+xqRM1lRZi+jc+P4s0Q2Swa9SZ /es/languages/wasm.js
sha384-uzmmqQcIHz0M3XZly5Wr5ot2IVVjvSbjexI0IfffNzKVN8kDzWaHfX7q16m81ewg /es/languages/wasm.min.js
sha384-naVvROnu/Xh0a2U+Zbo1PCUpVcvb2mIYj+12LBCq30BPfM5sd3KIIMto0F90zLTY /es/languages/xml.js
sha384-/6FAczVD2jjWxOecQfrwd6aRqgUC6xSpi+YyBbrxiquSInhnJ2/GI+LYOx1gysd9 /es/languages/xml.min.js
sha384-Y6HfAfby3E/gZ7RT5yQA80KnR42UcSUBxBq2mXm4myyxkc3ArX7Emu5xboQiBHDs /es/languages/yaml.js
sha384-6BVzIlZS7lKlZZ7DIR25IXhC5XJZ7xAGLy5VOZqQ7zOitESJk1ggYe676OJOCyBf /es/languages/yaml.min.js
sha384-Wf3m+I5PA/Alb9yLYzowwC+f9kXG0b6+O7UWUbdcQwV5Xcsm8OX/ux9NiJLMc8/W /languages/bash.js
sha384-qvQAtAlbvrbFbHbWpggYLpAhvch0huDwDnlJqu1WUnBcBQC36V24ddmOOI07nx9R /languages/bash.min.js
sha384-F3+uGDgHvVw9BvszGGJM/4nnzAMekfgWZlW37zhCHz0Hz0m9NMueI5D77/jXYBT5 /languages/c.js
sha384-QF45z5+uEWm2RPbJ8NY14lpQ6xpyo05FqL3hCRi5vJgkuCKI4kV0uxp57ipYa2tD /languages/c.min.js
sha384-t3y/r5T2ynoxlbqoW08EJ6VyH1r9YBojFoV0Ms+GoDUIm3v2OPAWQONHYMzbxQ2K /languages/cpp.js
sha384-nS5f6M1VxJaD0EetNOx3yRPTbKP4KE5yXpwDhIw4yhuYmQ3sMRjnc4NJU7IG1Ooz /languages/cpp.min.js
sha384-xU9Z231Ya1+gu98AbN8kqMK/atvbi102LgZQFQROt2QuttNV5J91gsHO34+3s5ib /languages/csharp.js
sha384-KF092af/Usnd4uAlZ+e16cvyAzVWa0u098ivyGZgpPdw77vweDmvXVpg4AMuGhAx /languages/csharp.min.js
sha384-sbiPCE8z7tdhYUIRCfibrJm8dwYhw2AQy0ZIIM37IpQDE3riifOuZgJqyaxzP3eI /languages/css.js
sha384-KzVoMnBQ9/zd/fGPAUThD3uRIU69LiqkLEuln5IUegBxOGX6a2jjdpOZQTPf+2vz /languages/css.min.js
sha384-KWwX2ZQpby9T7G1coaJTNzyp1kE1zg06UIGXVKxBJNt0qz0cPALTAnOvxQcL4SPO /languages/diff.js
sha384-tK6yssqDvwSM6Muqx3WVwOVTIuJjuT+A/Th+4s7DmSLwD9Cdyp3jklnB7krHtoij /languages/diff.min.js
sha384-vcm9HBtWMW4OD5VEGXIG09NhHHBpUP/u9Pg+i33H1HLW3IQCMj2z7CG4kTuiSnn7 /languages/go.js
sha384-irMI6vxZ9Jnehy1YUhk6t4cyDOjhR9ldTf3CrHlFG4du3Ej5aHi6O7znYf11Y3EW /languages/go.min.js
sha384-h5RtLXlIzJzsf0KtclWqSpQEo5iFmlFxcUFimkx3674diMMrU83oZQXUlx68XIAz /languages/graphql.js
sha384-aCoPicKYJjo4HPmEkA5aerGwwpfoNe6lNDLmM0/gpvS/h1/5xXnBqmp+m0nHcDEz /languages/graphql.min.js
sha384-0hAk3c9LOWUpZvU8dZxxAqvPXM5suNs6XYbD8fffILjSBmHPYvKk/JW766aUq8JZ /languages/ini.js
sha384-aDyJYS2ywfDJVhFMKSmceycZegqg5DvBjT3VK8vIa0GisKoKqcRpkp/rnWPB9fz+ /languages/ini.min.js
sha384-E7NaruHw2D4Hld9WTtFOmk3t20DZzkznd/z3/3Y7RF/xq+prjEF0xMaUt8aBp6fv /languages/java.js
sha384-280+IyeutBFg7dhIOBx/f4L74p/ivzvggA1vQmPvUTel01eQYkUT2JlFmXxxqYKC /languages/java.min.js
sha384-oJv/SIk/uwZuEoycM9fO7iOXn3RPEYxKAh3AQ98GQIIy9YjSLjjc+nfIa+NYs+37 /languages/javascript.js
sha384-nwMnfkqAsll30ZS8Gy3p3Fu1zNgvWfB76QlLz38dXLLAVkS0hw3dF8dtRgdRNBTo /languages/javascript.min.js
sha384-uJIXVGL7nRHcLVOHjongHUl3dUtMUF7ns9ffFVPHs2GYx2jgX+KkoEufE8SI6Ri4 /languages/json.js
sha384-byTGN1e9uAh/G5tS+GQFLAZO29faDl45LJ8wi4VTM5+2Bd/kiVioFKoE+K9dW5bY /languages/json.min.js
sha384-f1hcnyojslVdX9C8oFxhvoeR1I+tBBC4tV/T/DwZp5nqh7xxwOwLzq9H6aU383BF /languages/kotlin.js
sha384-xwPTJ3tOmq4a9FnFiGeDHM3hbVBSiH+bDLx1i6jiyL6SJfs65r2fb6r6takdOjcy /languages/kotlin.min.js
sha384-ItHa8M4CN/6KbL7tGx+TOCrdXi/5gxWFPuwCtvZ5G5OY0TcZ43ePpv9UzMu9wVjQ /languages/less.js
sha384-n9+SjQfDc/Re9gOQAXFZvsbumldjMpPVgxCSCPR0t4uf3ifqtjHTXo7FYvSS2fDl /languages/less.min.js
sha384-jKnfsW9Q12Duo09oOW+DYitiF8oydDNu44THYyOGigEH6G0QmE4SUpcvNdGIpare /languages/lua.js
sha384-c0Owpo0oXSI84S/OZ6fTQbYr6qDZq9UkIa5zJfeDgeYPf/hKobR+TdlWyaKo09WF /languages/lua.min.js
sha384-3/K3QZi7hgRwz6W1o5dDrMJ4n+YEMXWC47MpiDigiAkGK5gUsRazxV3x8KbveArN /languages/makefile.js
sha384-gWjkhoReq2V/dXWwRNHRRwW3tZX1t6FUj4S1LrDUEAS8CAVFkX44TsSRNn/J5ZGd /languages/makefile.min.js
sha384-W2TafuKC8o0lIG/q/UtlQcj73TYizRbFALDYD+j0MUsvoACCht1u6vj2GeElOYsI /languages/markdown.js
sha384-7QCQI7k32axXmoG/qQ17HxHMBJiRhI6sgsvI6WngjHwME1YTIh89WUJFtBymUtF8 /languages/markdown.min.js
sha384-MwEJbfEXMgJ/RpuoHds09tjWZq1IrkIOA6g45DaPdMK3nCTAHEd+LtFsmFrhRNVu /languages/objectivec.js
sha384-O1ghtPd3imqO1eTKvOzo5ZMhtoUTuBoeNCBQicMy5SX0+G0Gkpqmasg5B7w2UxxS /languages/objectivec.min.js
sha384-3093P4S+SSZDu1CN/vTHU+2jfuu2N2BgI/c6tp0p1ovw6jSfIUU/uaLiGnOkX32o /languages/perl.js
sha384-JvWfExrVz+Olhc6b9RJck2nGMIFrBVJ+yR71TJG8CM+IqT4UDSNCgXCMtcW0ZgjO /languages/perl.min.js
sha384-mSER6N8qHt9+wgRQmDoDZSjh2qk4DcY2zbcUAIAL8Tm0IwUqlJMBa5lYubKelnDW /languages/php.js
sha384-c5AUju/3Q7iSqEJC44Ak5dqnCT6Y47qlR7ba+nag3m6MksY725zG+5P2LcGVKmS9 /languages/php.min.js
sha384-v9VBLoQySyoiUDUuXg76OAIqPbdG/vrq25YRF8oXZLD+5zSLWWrlMFxo4FEALFJU /languages/php-template.js
sha384-o2YROgQyYTr5bIw6UKFBKWqy3ynu9fgBd1ZeLR0bCgrT/Ya0WdNiVzbyRLAcuRg/ /languages/php-template.min.js
sha384-wlLZwTYeJjACnIF0rpdaLeuu0JnPBlwKgAd7vjuxQt+hfTZGmBKAF8fBdJl+UESg /languages/plaintext.js
sha384-KWXoyaow9pUBR3wmaqW0lp0v7lstTqY8F0A+LRIUftlF3ZN9s585CiEH4uPkJMWE /languages/plaintext.min.js
sha384-gqHMIbOyU+OHUK97vym7NTsVZu89IZ/yIIYPn0xU+ssomVIu7aIh+XWTY98lcspE /languages/python.js
sha384-USFuMzADnUBxYLNXa09c0M5Sn44IvOpCDUNN39ig1aXZPRt3agPKi+Xeq7qNquPt /languages/python.min.js
sha384-RMwPjrXIX+entWHBVzTz+iqMj6TxIaU65j8GOeJQYPXMgfqntY4wDrtR62xDUv2I /languages/python-repl.js
sha384-hgx3VkFSWhhe+cgOeLAgDj3vpscm7F8R+/L/ZYvuG5YlpYeSUeLWDkMlhe65fGMM /languages/python-repl.min.js
sha384-nrUC7LPtIjCdollSWmoknhAxtwExevLdE204YOh+WQQ/AnDXAFc1Dj94nYRFgnGD /languages/r.js
sha384-Y95UWKm9RfG9palUiy9QoQZpRGVAiIPJqmsLJMt1RFAfjeU2Unpowcp8/rfy3RaT /languages/r.min.js
sha384-kUarMq98ayzpINCiJT/1tfT4eVVBR2simdF4NPrJaJUYCFCqMyOC4ALLmVqOgkqi /languages/ruby.js
sha384-S5hzVwCpwyRUnFG0GamXHy1+l3YuuZwBX/K+yTdeuvATzKJA++qelCXzhDnkOH3h /languages/ruby.min.js
sha384-OREw/iwH8YcSD+DoYGrHGDQRAW0uFH1jb6/Y0rpOajJWnaglDmrFBU4u7rH3DdWU /languages/rust.js
sha384-gXr+ZmPc0BGsFPsgnHVu0ZNmaHXQWehiyuxy++jGvtPLF01MMexm67eX3NpDLauz /languages/rust.min.js
sha384-wvv5eAraYmrQcBac5yf30qpsDuBrnmxCEq2TebQ9dZJSz1B5Y0TAiPmswUQCZ3Vm /languages/scss.js
sha384-3qpnwvbQ9OLurXws/PXGdMmKWogYbfxl3SF6Fo/LDeosmhbo3kllJYXw3mz8rIrt /languages/scss.min.js
sha384-wVnwy3LKkeT6T5qux/n4oyptYIsF/wNbQ+ERTgMfQJHDdKrCBMe/ZfctrJ2F+8iC /languages/shell.js
sha384-Y7fbBhSZ4Lp+E2/SV6vPIEAOBdbENEzh4KPFwgERqOtTMurxKxbS3OrNC6BGOyDJ /languages/shell.min.js
sha384-EQBna6gMo3kRByPbIz9OPDcPsLzYQW5ruLuMPlFnHVQo+rNuQ76JeDjm45THgn4X /languages/sql.js
sha384-OusjCUZEsZEpeX0SycA753AEK6zMKNgZ2s0/ehkgvksJr5H8yG7YK/N6XGXuda8X /languages/sql.min.js
sha384-SlK5o3hWhMyIaL/6XWMN8rNMZG6IJ6/fDl1fpkgSK7aD3c6AZKpqh/5z2BqllJ0m /languages/swift.js
sha384-DDd3fEzQW+bu6sxnH6azR3Q2vX8E8f/5FiRa0DrehsnIJQAN0dBXdvQ2AW2J+WAa /languages/swift.min.js
sha384-kTx00lHqhLhKkJSXIrd/vt3Fcp8N9Vnu3HFdok5Z/YsMCnnp+xeBu7bCS6sgRQD6 /languages/typescript.js
sha384-X0wocx1dBUY/PJun5KKf0D4RWuLTmkeVIVFdn+2VLylZpORa2e3yuOhbNKt/3ShX /languages/typescript.min.js
sha384-SvDdjNpmwfnWDd+f+h5KLHZGJIYgpOREl+p0Kx+v/VE4jFXQvR1Qf3wUpVY74IX4 /languages/vbnet.js
sha384-VT54Jw6MaDry0mTYwk0/qyvpZv0wkye4jZiMd9gfAjh0pzyycFeH83XbESchWKSe /languages/vbnet.min.js
sha384-5pAb+4Q9l88C0JVPT4IjYrG0rw3x8203DrKgQCg3A8CGQy8GOzqco9EjgrD+kTGf /languages/wasm.js
sha384-Ku9MDwfc8IqDgBxiHDk1SU278znoqmHUmbz6gSAW5oJUngb68de0J4z7xETcVM6g /languages/wasm.min.js
sha384-Gfgoqdc5pKlbMc4bjTwi90h5WAjklb5wf88fYB2TYfcbHU5sWbu/6wB09eGIEOQQ /languages/xml.js
sha384-HFTcfbYGG1YmjsJDsgCUWLFDlHQwRWAEuw0K3zr74KjGcofLgK3KQ/njZtdYa/K+ /languages/xml.min.js
sha384-KrQ2RGktVAkU2TcrTzhHXNca5FVp2Q00A4xP02RALofbQgVGtS98yhLbU7IIniCd /languages/yaml.js
sha384-H/ryvYuTCbjrBCVjy/WO1PNfwS1hYkQFwDbIWOs1bl+h4vO3JNhjIUFZztyo7mkL /languages/yaml.min.js
sha384-38p40hhrL4C3v6tqyhQYvwUZK4e6AHtglGmiRPDgOjJE5OEgUgzhypKFynXUeUaf /highlight.js
sha384-MMoDzT1b7lPEyqjwmb+1UUGC0Z/Qp7BrRKOOyjvYRXpFuCAxDTFQ28nr2cA7RYmm /highlight.min.js
```

