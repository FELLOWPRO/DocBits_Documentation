# 自动提取税码

## **在哪里启用**

1. 转到 **Settings → Document Processing → Classification and Extraction**。
2. 启用 **Auto extract tax code**。

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="English automatic tax-code extraction settings."><figcaption><p>英文版自动提取税码设置。</p></figcaption></figure>

## **它有什么作用？**

* 启用后，系统会**自动填充 tax code 字段**（在 **Validation Screen** 中），前提是已设置 **tax code 字段**。



* 用于确定税码的逻辑如下表所述。

<table data-full-width="true"><thead><tr><th>发票 Document type</th><th></th><th>Tax Code</th><th>或在 Text field 中</th><th>PO number</th><th>供应商所在国家/地区</th><th>规则</th></tr></thead><tbody><tr><td>Cost Invoice</td><td>含税额</td><td>NAGDH</td><td>LD + %（按最高 ABS 金额取整）</td><td>空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区为公司所在国家/地区时</td></tr><tr><td>Cost Invoice</td><td>不含税额</td><td>NAGD0</td><td>LD + %（按最高 ABS 金额取整）</td><td>空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区为公司所在国家/地区时</td></tr><tr><td>Cost Invoice</td><td>不含税额</td><td>EUDH</td><td>ED 0 %</td><td>空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区与公司所在国家/地区不同，且属于国家/地区表 (tcmcs010) 中的欧盟国家/地区时</td></tr><tr><td>Order invoice</td><td>含税额</td><td>NAHGH</td><td>IG + %（按最高 ABS 金额取整）</td><td>非空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区为公司所在国家/地区时</td></tr><tr><td>Order invoice</td><td>不含税额</td><td>NAHG0</td><td>IG + %（按最高 ABS 金额取整）</td><td>非空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区为公司所在国家/地区时</td></tr><tr><td>Order invoice</td><td>含税额</td><td>EUGH</td><td>ED 0 %</td><td>非空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区与公司所在国家/地区不同，且属于国家/地区表 (tcmcs010) 中的欧盟国家/地区时</td></tr><tr><td>Cost Invoice</td><td>不含税额</td><td>IMGD</td><td>ID 0 %</td><td>空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区与公司所在国家/地区不同，且在国家/地区表 (tcmcs010) 中不是欧盟成员国时</td></tr><tr><td>Order invoice</td><td>含税额</td><td>IMHG</td><td>IG 0 %</td><td>非空</td><td>可以是 Tax ID 的前 2 位数字 <br>或供应商地址所在国家/地区 tccom120.cadr  -->  tccom130.cadr 字段 tccom130.ccty</td><td>当国家/地区与公司所在国家/地区不同，且在国家/地区表 (tcmcs010) 中不是欧盟成员国时</td></tr></tbody></table>
