# Buddy

Sends photos and GIFs to a Buddy screen over Bluetooth. Nothing here needs a Mac.

## 1. Put this on GitHub
1. Make a free account at github.com, then create a new **public** repository called `buddy`.
   Public keeps the builds and the web page free. These files contain nothing private.
2. On the new repository's page, click **uploading an existing file**.
3. Unzip this download, open the `BuddyOnline` folder, select everything inside it
   (including `.github`) and drag it onto the page. Click **Commit changes**.
4. Check the repository shows a `.github` folder. If it doesn't: Add file > Create new file,
   name it `.github/workflows/build.yml`, and paste in the contents of that file.

## 2. Quick way: use it as a web page
1. Settings > Pages > Branch: `main`, folder `/ (root)`, Save. Wait a couple of minutes.
2. Your page is `https://YOUR-NAME.github.io/buddy/`.
3. iPhone: install the free **Bluefy** app and open that address inside it.
   Android: open it in Chrome. Then menu > Add to Home screen if you like.

## 3. Real apps
1. Open the **Actions** tab and click the latest **Build phone apps** run.
2. When both jobs are green, download **Buddy-Android** and **Buddy-iPhone** at the bottom, and unzip them.

**Android:** copy `Buddy.apk` to the phone, tap it, and allow installing from that source.
To update later, uninstall the old one first.

**iPhone:** on Windows, install iTunes and iCloud from Apple's website (not the Microsoft Store),
then Sideloadly from sideloadly.io. Plug in the iPhone, drag in `Buddy.ipa`, enter your Apple Account
and press Start. On the iPhone, turn on Settings > Privacy & Security > Developer Mode, and trust your
account in Settings > General > VPN & Device Management. With a free account, repeat this every 7 days.

## Changing the app
Edit `index.html`. The web page and both apps rebuild from it.
