```
pip install dbt-snowflake
```

```
    mkdir my_dbt_project
    cd my_dbt_project
```

```
dbt init
```

```sql
-- ays8ms Alyssa Samuel
CREATE USER USER_ays8ms  PASSWORD = 'DS5111ays8ms' LOGIN_NAME = 'ays8ms@virginia.edu' DISPLAY_NAME = 'Alyssa Samuel' FIRST_NAME = 'Alyssa' LAST_NAME = 'Samuel' EMAIL = 'ays8ms@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_ays8ms;
-- epx8hh Louis Cocks
CREATE USER USER_epx8hh  PASSWORD = 'DS5111epx8hh' LOGIN_NAME = 'epx8hh@virginia.edu' DISPLAY_NAME = 'Louis Cocks' FIRST_NAME = 'Louis' LAST_NAME = 'Cocks' EMAIL = 'epx8hh@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_epx8hh;
-- fcn2ay Kevin Guan
CREATE USER USER_fcn2ay  PASSWORD = 'DS5111fcn2ay' LOGIN_NAME = 'fcn2ay@virginia.edu' DISPLAY_NAME = 'Kevin Guan' FIRST_NAME = 'Kevin' LAST_NAME = 'Guan' EMAIL = 'fcn2ay@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_fcn2ay;
-- jch7aa Joshua Hall
CREATE USER USER_jch7aa  PASSWORD = 'DS5111jch7aa' LOGIN_NAME = 'jch7aa@virginia.edu' DISPLAY_NAME = 'Joshua Hall' FIRST_NAME = 'Joshua' LAST_NAME = 'Hall' EMAIL = 'jch7aa@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_jch7aa;
-- jsk2zs Margaret Lindsay
CREATE USER USER_jsk2zs  PASSWORD = 'DS5111jsk2zs' LOGIN_NAME = 'jsk2zs@virginia.edu' DISPLAY_NAME = 'Margaret Lindsay' FIRST_NAME = 'Margaret' LAST_NAME = 'Lindsay' EMAIL = 'jsk2zs@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_jsk2zs;
-- kbk8vh Katherine Kelleher
CREATE USER USER_kbk8vh  PASSWORD = 'DS5111kbk8vh' LOGIN_NAME = 'kbk8vh@virginia.edu' DISPLAY_NAME = 'Katherine Kelleher' FIRST_NAME = 'Katherine' LAST_NAME = 'Kelleher' EMAIL = 'kbk8vh@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_kbk8vh;
-- khb9gd Jerry Singh
CREATE USER USER_khb9gd  PASSWORD = 'DS5111khb9gd' LOGIN_NAME = 'khb9gd@virginia.edu' DISPLAY_NAME = 'Jerry Singh' FIRST_NAME = 'Jerry' LAST_NAME = 'Singh' EMAIL = 'khb9gd@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_khb9gd;
-- mm3dc Maheen Mubashar
CREATE USER USER_mm3dc  PASSWORD = 'DS5111mm3dc' LOGIN_NAME = 'mm3dc@virginia.edu' DISPLAY_NAME = 'Maheen Mubashar' FIRST_NAME = 'Maheen' LAST_NAME = 'Mubashar' EMAIL = 'mm3dc@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_mm3dc;
-- nnu7hu Nicolas Edier
CREATE USER USER_nnu7hu  PASSWORD = 'DS5111nnu7hu' LOGIN_NAME = 'nnu7hu@virginia.edu' DISPLAY_NAME = 'Nicolas Edier' FIRST_NAME = 'Nicolas' LAST_NAME = 'Edier' EMAIL = 'nnu7hu@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_nnu7hu;
-- qck2qg Chelsey Blowe
CREATE USER USER_qck2qg  PASSWORD = 'DS5111qck2qg' LOGIN_NAME = 'qck2qg@virginia.edu' DISPLAY_NAME = 'Chelsey Blowe' FIRST_NAME = 'Chelsey' LAST_NAME = 'Blowe' EMAIL = 'qck2qg@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_qck2qg;
-- szp2fv Jimmy Carter
CREATE USER USER_szp2fv  PASSWORD = 'DS5111szp2fv' LOGIN_NAME = 'szp2fv@virginia.edu' DISPLAY_NAME = 'Jimmy Carter' FIRST_NAME = 'Jimmy' LAST_NAME = 'Carter' EMAIL = 'szp2fv@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_szp2fv;
-- vkx7ss Zahra Nouri
CREATE USER USER_vkx7ss  PASSWORD = 'DS5111vkx7ss' LOGIN_NAME = 'vkx7ss@virginia.edu' DISPLAY_NAME = 'Zahra Nouri' FIRST_NAME = 'Zahra' LAST_NAME = 'Nouri' EMAIL = 'vkx7ss@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_vkx7ss;
-- vun4kt Elisa de la Vega Ricardo
CREATE USER USER_vun4kt  PASSWORD = 'DS5111vun4kt' LOGIN_NAME = 'vun4kt@virginia.edu' DISPLAY_NAME = 'Elisa de la Vega Ricardo' FIRST_NAME = 'Elisa' LAST_NAME = 'de la Vega Ricardo' EMAIL = 'vun4kt@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_vun4kt;
-- wsr7qr Shawn Gmurek
CREATE USER USER_wsr7qr  PASSWORD = 'DS5111wsr7qr' LOGIN_NAME = 'wsr7qr@virginia.edu' DISPLAY_NAME = 'Shawn Gmurek' FIRST_NAME = 'Shawn' LAST_NAME = 'Gmurek' EMAIL = 'wsr7qr@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_wsr7qr;
-- tst8wq Test User
CREATE USER USER_tst8wq  PASSWORD = 'DS5111tst8wq' LOGIN_NAME = 'tst8wq@virginia.edu' DISPLAY_NAME = 'Test User' FIRST_NAME = 'Test' LAST_NAME = 'User' EMAIL = 'tst8wq@virginia.edu' MUST_CHANGE_PASSWORD = FALSE DEFAULT_ROLE = DS5111_DBT;
GRANT ROLE DS5111_DBT TO USER USER_tst8wq;
```

account: RJA95216

schema: DBT

compute: COMPUTE_WH

database: DS2508


cat ~/.dbt/profiles.yml


```yaml
myfirstproject:
  outputs:
    dev:
      account: RJA95216
      database: DS2508
      password: DS5111tst8wq
      role: DS5111_DBT
      schema: DBT
      threads: 1
      type: snowflake
      user: tst8wq@virginia.edu
      warehouse: COMPUTE_WH
  target: dev
```
