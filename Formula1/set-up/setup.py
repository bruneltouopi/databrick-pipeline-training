def init_spark():
    storage_account_key = dbutils.secrets.get(scope="formula1-scope", key="formular1dl-account-key")
    spark.conf.set("fs.azure.account.key.formula1dl19853.dfs.core.windows.net", storage_account_key)