
from libraries.supabase.session import SupabaseSessionMaker, SupabaseCredentials


# Create supabase database connection
DATABASE_URL = SupabaseCredentials(
    a_key="f114f16b78aa421b96b0add44df9ef1d",
    s_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InNsYnp0c3JlYnhnbHR5ZWVvZXBoIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1ODYxMjA3MiwiZXhwIjoyMDc0MTg4MDcyfQ.COCVL4FXlFdM1jie28LZvy5-8CJPmUZfLFrpq0vrznc",
    url="https://slbztsrebxgltyeeoeph.supabase.co"
)

SessionLocal = SupabaseSessionMaker(DATABASE_URL)
