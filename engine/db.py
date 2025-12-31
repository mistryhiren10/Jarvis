#import sqlite3
import sqlite3

con = sqlite3.connect("jarvis.db")
cursor = con.cursor()



#query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
#cursor.execute(query) 

#query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), path VARCHAR(100))"
#cursor.execute(query)

#websites = [
    # Search Engines
#   ("Google", "https://www.google.com"),
#   ("Bing", "https://www.bing.com"),
#   ("Yahoo", "https://www.yahoo.com"),
#   ("DuckDuckGo", "https://duckduckgo.com"),
#   ("Ask", "https://www.ask.com"),

    # Social Media & Messaging
#   ("Facebook", "https://www.facebook.com"),
#   ("Twitter", "https://www.twitter.com"),
#   ("Instagram", "https://www.instagram.com"),
#   ("LinkedIn", "https://www.linkedin.com"),
#   ("Reddit", "https://www.reddit.com"),
#   ("Snapchat", "https://www.snapchat.com"),
#   ("WhatsApp Web", "https://web.whatsapp.com"),
#   ("Telegram Web", "https://web.telegram.org"),

    # Video & Music
#   ("YouTube", "https://www.youtube.com"),
#   ("Netflix", "https://www.netflix.com"),
#   ("Prime Video", "https://www.primevideo.com"),
#   ("Twitch", "https://www.twitch.tv"),
#   ("Spotify", "https://www.spotify.com"),
#   ("SoundCloud", "https://www.soundcloud.com"),
#   ("Deezer", "https://www.deezer.com"),
#   ("Apple Music", "https://music.apple.com"),
#   ("jiohostar","https://www.hotstar.com"),

    # Tech, Development & Education
#   ("GitHub", "https://github.com"),
#   ("Stack Overflow", "https://stackoverflow.com"),
#   ("GeeksforGeeks", "https://www.geeksforgeeks.org"),
#   ("W3Schools", "https://www.w3schools.com"),
#   ("MDN Web Docs", "https://developer.mozilla.org"),
#   ("Kaggle", "https://www.kaggle.com"),
#   ("Coursera", "https://www.coursera.org"),
#   ("Udemy", "https://www.udemy.com"),
#   ("edX", "https://www.edx.org"),
#   ("freeCodeCamp", "https://www.freecodecamp.org"),

    # Productivity & Utilities
#   ("Gmail", "https://mail.google.com"),
#   ("Outlook", "https://outlook.live.com"),
#   ("Google Drive", "https://drive.google.com"),
#   ("OneDrive", "https://onedrive.live.com"),
#   ("Notion", "https://www.notion.so"),
#   ("Trello", "https://trello.com"),
#   ("Slack", "https://slack.com"),
#   ("Canva", "https://www.canva.com"),
#   ("Zoom", "https://zoom.us"),

    # News & Media
#   ("BBC", "https://www.bbc.com"),
#   ("CNN", "https://www.cnn.com"),
#   ("The New York Times", "https://www.nytimes.com"),
#   ("The Guardian", "https://www.theguardian.com"),
#   ("NDTV", "https://www.ndtv.com"),
#   ("Reuters", "https://www.reuters.com"),
#   ("Al Jazeera", "https://www.aljazeera.com"),

    # Online Shopping
#   ("Amazon", "https://www.amazon.com"),
#   ("Flipkart", "https://www.flipkart.com"),
#   ("eBay", "https://www.ebay.com"),
#   ("AliExpress", "https://www.aliexpress.com"),
#   ("Walmart", "https://www.walmart.com"),
#   ("Best Buy", "https://www.bestbuy.com"),

    # Travel & Maps
#   ("Google Maps", "https://maps.google.com"),
#   ("Booking.com", "https://www.booking.com"),
#   ("Airbnb", "https://www.airbnb.com"),
#   ("Expedia", "https://www.expedia.com"),

    # Cloud & DevOps
#   ("Google Cloud", "https://cloud.google.com"),
#   ("AWS", "https://aws.amazon.com"),
#  ("Heroku", "https://www.heroku.com"),
#  ("DigitalOcean", "https://www.digitalocean.com")

#conn = sqlite3.connect('jarvis.db')
#cursor = conn.cursor()

#Application = [
#    ("Brave", r"C:\Users\Mistry hiren\AppData\Local\BraveSoftware\Brave-Browser\Application\brave.exe"),
#    ("Edge", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
#    ("Legion Arena", r"C:\Program Files (x86)\Lenovo\Legion Arena\Legion Arena.exe"),
#    ("Chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
#    ("DB browser", r"C:\Program Files\DB Browser for SQLite\DB Browser for SQLite.exe"),
#    ("EXCEL", r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"),
#    ("Lenovo now", r"C:\Program Files (x86)\Lenovo\LenovoNow\x86\LenovoNow.exe"),
#    ("OneDrive", r"C:\Program Files\Microsoft OneDrive\OneDrive.exe"),
#    ("ONENOTE", r"C:\Program Files\Microsoft Office\root\Office16\ONENOTE.EXE"),
#    ("POWERPNT", r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"),
#    ("VS code Community", r"C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\IDE\devenv.exe"),
#    ("VS code Installer", r"C:\Program Files (x86)\Microsoft Visual Studio\Installer\setup.exe"),
#    ("Windhawk", r"C:\Program Files\Windhawk\windhawk.exe"),
#    ("WINWORD", r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"),
#    ("Winrar", r"C:\Program Files\WinRAR\WinRAR.exe"),
#    ("Powershell", r"C:\Windows\System32\WindowsPowerShell\v1.0\PowerShell_ISE.exe"),
#    ("SQLiteStudio", r"C:\Program Files\SQLiteStudio\SQLiteStudio.exe"),
#    ("MySQLWorkbench", r"C:\Program Files\MySQL\MySQL Workbench 8.0 CE\MySQLWorkbench.exe"),
#    ("PacketTracer", r"C:\Cisco Packet Tracer 8.2.1\bin\PacketTracer.exe"),
#    ("NVIDIA", r"C:\Program Files\NVIDIA Corporation\NVIDIA App\CEF\NVIDIA App.exe")
#]

#query = "INSERT INTO sys_command (name, path) VALUES (?, ?)"
#cursor.executemany(query, Application)
#conn.commit()
#conn.close()

#import sqlite3

# replace all websites with the new list
#all_websites = {
#    ("youtube", "https://www.youtube.com"),
#    ("google", "https://www.google.com"),
#    ("github", "https://www.github.com"),
#    ("gmail", "https://mail.google.com"),
#    ("facebook", "https://www.facebook.com"),
#    ("twitter", "https://www.twitter.com"),
#    ("instagram", "https://www.instagram.com"),
#    ("stackoverflow", "https://stackoverflow.com"),
#    ("reddit", "https://www.reddit.com"),
#    ("linkedin", "https://www.linkedin.com"),
#    ("netflix", "https://www.netflix.com"),
#    ("amazon", "https://www.amazon.com"),
#    ("chatgpt", "https://chat.openai.com"),
#    ("spotify", "https://www.spotify.com"),
#    ("wikipedia", "https://www.wikipedia.org"),
#    ("canva", "https://www.canva.com"),
#    ("drive", "https://drive.google.com"),
 #   ("classroom", "https://classroom.google.com"),
 #   ("zoom", "https://zoom.us"),
 #   ("outlook", "https://outlook.live.com"),
 #   ("bing", "https://www.bing.com"),
#    ("duckduckgo", "https://www.duckduckgo.com"),
#    ("codepen", "https://codepen.io"),
#    ("replit", "https://replit.com"),
#    ("medium", "https://www.medium.com"),
#    ("notion", "https://www.notion.so"),
#    ("airtable", "https://airtable.com"),
 #   ("figma", "https://www.figma.com"),
 #   ("coursera", "https://www.coursera.org"),
 #   ("udemy", "https://www.udemy.com"),
  #  ("khanacademy", "https://www.khanacademy.org"),
#    ("leetcode", "https://leetcode.com"),
#    ("hackerrank", "https://www.hackerrank.com"),
 #   ("codeforces", "https://codeforces.com"),
  #  ("openai", "https://www.openai.com"),
  #  ("cloudflare", "https://www.cloudflare.com"),
#    ("twitch", "https://www.twitch.tv"),
#    ("pinterest", "https://www.pinterest.com"),
#    ("deepl", "https://www.deepl.com"),
#    ("pixabay", "https://pixabay.com"),
#    ("unsplash", "https://unsplash.com"),
#    ("quora", "https://www.quora.com"),
#    ("fiverr", "https://www.fiverr.com"),
#    ("freelancer", "https://www.freelancer.com"),
#    ("indeed", "https://www.indeed.com"),
#    ("flipkart", "https://www.flipkart.com"),
#    ("snapchat", "https://www.snapchat.com"),
#    ("telegram", "https://web.telegram.org"),
#    ("whatsapp", "https://web.whatsapp.com"),
#    ("discord", "https://discord.com"),


# Connect and create table if it doesn't exist
#con = sqlite3.connect("jarvis.db")
#cursor = con.cursor()

#cursor.execute("""
#CREATE TABLE IF NOT EXISTS web_command (
 #   id INTEGER PRIMARY KEY AUTOINCREMENT,
  #  name TEXT NOT NULL UNIQUE,
   # url TEXT NOT NULL

#""")

# Insert all sites, skip duplicates
#for name, url in all_websites:
 #   try:
  #      cursor.execute("INSERT INTO web_command (name, url) VALUES (?, ?)", (name, url))
   # except sqlite3.IntegrityError:
    #    print(f"'{name}' already exists — skipping.")

#con.commit()
#con.close()

#print("All website URLs added to web_command!")