# Friends and chat

OpenPak keeps **one account friend list**. A request appears as sent for the sender
and received for the other player. You can send a request from one device and
accept it on another linked to the receiving account. One acceptance is enough.

Open **Friends** in the app or [your account](https://openpak.org/account) to check
both directions. If a console does not show the request, refresh its friend list
or use the app. A notification depends on the device and its connection.

Wii and DS games keep separate in-game lists. Some consoles only show requests
or require mutual registration.

## Discord on Switch

The experimental Discord app for Switch is still in development. It is separate from OpenPak Community. The GameShare test build replaces the Rewards shortcut and shows the OpenPak server and your recent private and group conversations, including chats with people outside OpenPak. Linking Discord to OpenPak does not sign you in to the Switch app.

If Discord declines phone approval, check the message where the QR code appeared. Close the app for at least five seconds before trying again later. This test build cannot complete a CAPTCHA. Keep your QR code private.

To test notifications, open Discord, sign in, close it and resume a game. Ask a friend to send a direct message. While the Switch stays online, look for a “New message” alert without the sender or message text. In-game delivery is still being tested.

There is no supported installation yet. The unofficial client carries a risk of account restrictions. Anyone with access to the saved sign-in data on your SD card could use your account.

## Friend codes

Each linked console gets a friend code. Switch codes look like `SW-1234-5678-9012` (twelve hex
digits). When you type one, case does not matter and the `SW-` prefix and the dashes are
optional. Your codes are listed on your [account page](https://openpak.org/account).

Wii and DS games show their own WFC friend codes; those are what you type to
[link a Wii or DS](account.md#link-a-console-or-emulator).

## Adding friends

- **On the website:** [openpak.org/account/friends](https://openpak.org/account/friends) →
  **Add by friend code** → **Send request**.
- **In the app:** the Friends tab.
- **On a console:** the console's own friend screens, which OpenPak answers.

The other person accepts or declines, and the friendship shows up on both sides. You can
remove a friend at any time.

## Official account (`PakkaOfficial`)

Every OpenPak account is linked to **`PakkaOfficial`** (display name **Pakka**) in the background so official game features and weekend gift drops can reach your account automatically.

- **Hidden from your friend lists:** `PakkaOfficial` does not appear in your visible friend list on the website, the OpenPak app, or your linked consoles (Switch, Wii U, 3DS, PS3, PS5, Xbox, Xbox 360), so it never clutters your friends list or consumes a console friend slot.
- **Direct messages disabled:** 1:1 DMs to `PakkaOfficial` are disabled — use **Ask Pakka** or the official updates channels instead.
- **Notifications and event gifts:** On [your account page](https://openpak.org/account), you can independently **mute official account notifications** or **opt out of official weekend event gifts** at any time.

## Presence

On versions with lobby status, Friends and the Community member list distinguish three states.

- **Online** means the person is signed in without a visible game.
- **Connected · Mario Kart 8 Deluxe** means the game has a live session. They could be in a menu, playing solo or in a room that isn’t listed.
- **In lobby · Mario Kart 8 Deluxe** means the game server lists that person in a public room. They may still be waiting for opponents. It doesn’t tell you whether a race has started or whether you can join.

Only supported games report public rooms. Leaving a room while keeping the game open returns the label to **Connected** on refresh. Private rooms, missing reports and temporary service failures also show **Connected**. Game sharing settings still apply. Offline friends stay in your list.

## Blocking

**Block** stops someone from sending you requests, messages or invitations. Blocked accounts
are listed on the friends page with **Unblock**.

In the upcoming network update, blocking cancels pending requests. Unblocking
does not resend them. An accepted friendship is hidden while either person has
a block in place and becomes visible again when both blocks are gone. Use
**Remove friend** to end a friendship.

## Chat

There is one conversation with each friend, on every surface: the website
([openpak.org/account/chat](https://openpak.org/account/chat)), the app and the console. A
message sent on the website is the one their console shows. You can only message friends.

### Desktop quick switcher

Press **Ctrl+K** (**⌘K** on Mac) or click the OpenPak logo in the expanded sidebar.
Type a page, channel, game, friend or joined group name. Include a console to narrow game results.
Type **@** to show only friends and available groups, then keep typing to filter. Selecting a friend opens a DM even if you have never messaged them. The switcher searches names and titles only.
Use **↑** and **↓** to select a result, **Enter** to open it and **Esc** to cancel.
Opening a game this way leaves your pinned games unchanged.

### Video on Windows ARM64

The native ARM64 desktop build uses Windows Media Foundation to play OpenVerse clips. Playback depends on the codecs installed on the device. If a clip does not play, check that the device can play the same video format in Windows Media Player.

### Start a private group

Open **DMs → New group** in the app or [Group messages](https://openpak.org/account/chat/groups) on the website. Name the group, select two to nine friends and send invitations. Everyone must be allowed to message each other. You can have up to 32 groups and invitations combined.

- Accept or decline an invitation in DMs. You can read only messages sent after you join. The owner can start chatting when someone accepts.
- Open a group to see participants and messages. Select **Earlier messages** to go back in pages of 100. **Latest messages** returns to the newest page.
- Use **Group actions → Mute** to exclude that group from the desktop badge and tray count. You can still read it and see unread counts in DMs.
- If someone blocks another participant or a friendship ends, the affected accounts lose access to the conversation. They can still leave it.
- **Leave group** deletes your group messages for everyone. If you own the group, **Close group** deletes the entire group and its messages. Both actions ask for confirmation in the app. On the website, expand the action and select the deletion button.

### Group message actions

Open **Message actions** beside a group message. In the app, select the three dots.

- Choose **Reply** to link to a message. The preview follows edits when you refresh. You can only see a preview if you could read the original after joining.
- Choose an emoji to react. Each member can use each emoji once per message. Tap your selected reaction again to remove it, or use **Remove** on the website.
- Choose **Pin** to save a message for the group. Members can unpin it. Open **Pinned messages** in the app or **Pins** on the website.
- Use **Search group** to find text across the history you can read. You can search within pins. **Earlier messages** continues through matching results. Reading search results or pins does not clear the conversation’s unread count.
- On your own message, use **Edit message** or **Delete message**. Confirming deletion clears the text, reactions and pin for everyone and leaves a deletion marker.

### Manage a private group

Open the conversation and select **Manage group** in the header or expand **Manage group** on the website. Only the owner sees these controls.

- **Rename** updates the title for members and invited friends.
- **Invite** a friend to join. The limit of ten people includes you and pending invitations. Only the owner sees the list of pending invitations. **Cancel invitation** frees a place.
- **Remove member** ends access and deletes that member’s messages for everyone. Review the confirmation before continuing. Someone you invite back can only read messages sent after they rejoin.
- **Transfer ownership** to a member who has joined. First resolve any pending invitations. After confirmation you remain a member and the new owner can manage or close the group. To leave without closing the group, transfer ownership first.

If an action is unavailable, refresh to check the latest membership and make sure everyone can message each other. Use the latest app or the website to close a group or decline an invitation.

### Send a private file

In a DM or private group, choose the paperclip in the app or the file picker on the website. Attach one PNG, JPEG, TXT or LOG up to 1 MiB. Use a short filename starting with a letter or number. Check screenshots and logs for personal information and credentials before sending.

Add an optional caption and send. Without one, the filename becomes the message text. Choose the filename to save a copy. Editing changes only the caption. To replace a file, delete the message and send a new one. The app keeps unsent attachments with drafts for the current session.

### View pictures in Community

In the mobile and desktop apps, select a PNG or JPEG thumbnail beside your draft to check the picture before you send it. Received pictures load inline in DMs, private groups and chat channels. Select a thumbnail to open it. Select the filename only if you want to save a copy.

Use **Zoom in**, **Zoom out** or pinch to resize, then drag to pan. Double-tap to zoom in or return to the full picture. **Fit image** resets the view. OpenVerse images and drawings use the same controls after you reveal any spoilers.

The app checks access again when opening or saving a chat attachment. If a preview is unavailable, select **Retry**. A deleted message or a change in permissions may prevent access. TXT and LOG files remain download-only.

### Return to an unfinished message

Open **DMs** and select **Drafts** to find unfinished messages, including
a first message to a friend. Only the draft label appears in the list.
**Unread** counts conversations with new messages and pending invitations.
Search matches group titles, friends and the latest direct message.

In the native app, leave a DM or private group and reopen it to resume typing.
The app remembers up to 64 drafts in memory for the current session.
Signing out or quitting clears them. Drafts stay on this device.
If a send was unconfirmed, retrying the same message reuses its original identifier
so the server can recognize duplicates.

### Search private messages

In the native app, open **DMs** and select **Search all messages** at the right of **Find a conversation**. Enter part of a message or filename and press Enter or the search icon. Choose **Files** or **Pinned** with or without a search term. The app checks friend DMs and joined groups. It skips deleted messages and masks spoiler text. Select a match to open it in context. Choose **Latest messages** to return to the newest messages.

Search downloads up to 12 history pages per batch. A plus beside the count means more history is available. Choose **Search more messages** to continue. The app checks the text on your device without sending your search term or marking results read. Results clear after two minutes without another batch, when the app is hidden, or when a private conversation update arrives. If a conversation is unavailable, retry the search.

### Find unread messages

Select **Unread** in DMs to see conversations with new messages. Select the unread count beside a conversation to clear it without opening the conversation. On the website, use **Mark as read**. These changes apply across devices.

Opening the latest messages in the foreground app clears the count. While you are searching or reading older messages, new messages stay unread. Your friend does not receive a read receipt. Messages from before this feature launched start as read.

### Follow replies and pin messages

Choose **Message actions → Reply** on a text message. A reply links to the original within the same conversation. An edit changes the preview. Deleting the original removes its text from the preview. **Quote reply** in the app copies an excerpt instead.

In the app, select a reply count or preview to read that branch of the conversation. The composer shows which message you are replying to. Select **Back to conversation** to return. Reading replies or pins alone keeps unrelated messages unread.

Either friend can pin or unpin a text message for both people. Select the pin icon in the app to filter the conversation. On the website, expand **Pinned on this page**. The website shows up to 200 messages per page. Select **Newer messages** for the next page. A preview is unavailable when the original is outside the current page.

### Edit, delete or react to a direct message

In the app, open **Message actions** beside the timestamp. On the [website](https://openpak.org/account/chat), expand **Message actions** under the message.

- Choose **Edit message** in the app or change your text on the website, then save. The message keeps its place and shows an edited label.
- Choose **Delete message** on your own text and confirm to remove it for both people. Copies, notifications and excerpts that someone already quoted may remain.
- Choose **React** in the app or select an emoji on the website. Select another to add it. Tap a selected reaction to remove it.

The app catches up on changes after reconnecting. Refresh the website to see a friend's changes. Older console clients may keep a local copy.

## Game invitations

Invitations sent from a game are delivered and listed at
[openpak.org/account/invitations](https://openpak.org/account/invitations) and in the app.
Reading them there does not use them up, so the console still receives them.

!!! note
    Invitations are partial during the alpha: they arrive, but joining a game from an
    invitation does not always work yet.

## Community pilot

Sign in with your OpenPak account. No invitation is needed. Community chat requires an active, unsupervised adult account with a recorded birthday. Opening the channel list creates ordinary membership without staff permissions. Pilot builds place
**Community** beside Chat on the account website and behind the forum icon on
the app’s Friends tab. The desktop app has its own sign-in screen and uses the same OpenPak account and [two-factor check](account.md). Sign in again when moving from the old preview.

New members see a private welcome from Pakka in **Updates**. Open the [setup guides](setup/index.md), read the rules or get help. Choose **Got it** to dismiss the welcome across your devices. You can still open Rules and Help afterward.

**Reporting a bug in Community**

Send `!help` on its own in your open private Bugs thread for setup tips,
service status and connection help. Pakka replies in the language of your
report. You can continue where you left off.

If Pakka asks five questions in a private Bugs thread, you can start again
in your preferred language before you finish. Send `!restart es` for Spanish,
`!restart pt` for Portuguese or `!restart en` for English. Pakka asks the
first question again. Earlier messages stay in the thread. Staff replies
aren’t translated automatically.

Where the Bugs channel allows ticket requests, send only `!ticket`,
`!ticket es` or `!ticket pt` there. Wait for the private thread before sharing
details. Never include passwords, sign-in codes or keys.

If your connection drops while you open a thread, wait for Community to
reconnect. If a reply still seems missing, reopen the same thread to check
its history before sending your answer again. You don’t need a new ticket.

Updates shows published announcements. Pakka checks its public Discord updates every minute. Keep Updates open to receive new posts automatically, or reopen Community on the website. Open Calendar for scheduled events. Enrolled players can
choose a channel and send text, reply, react or report a post. New messages
appear by the composer. Scroll up for earlier messages. Choose **Share** on
a message to send a link and optional note to another channel. Select the
preview to see the original, then **Latest** to return to current messages.

New to Community? Look for Pakka’s private welcome in **Updates** on
the web, desktop or Android. Check the rules, find your console setup
guide or ask the team for help. On Android, choose **Rules & help**.
Opening a link keeps the welcome available. Choose **Got it** to hide it
the next time you open Updates on any of these devices. If saving fails,
try again when you’re connected. Existing members won’t get a new greeting.

Open **Lobbies** in OpenPak Community on desktop or Android to see how many
players are connected to the network and how many occupied game sessions
are reporting. Each card shows one session, its game, player count and
capacity. On the web, desktop and Android (test build 3199 or later), cards
also show how many seats are open or whether the room is **Full**.
Open seats don’t grant access to a private room.

Search by game, filter for open seats or show sessions with friends.
Public rooms stay public. A private room still says **Private** when a
visible friend is there. Expand the card to see which friends are playing.
Other players stay anonymous. You still join in the game.

On the web, on desktop and in Android test build 3196 or later, choose **Public only** to hide private rooms.
Combine it with **Open seats only** to find public sessions with space.
**Clear filters** resets the search and all three filters. Hiding the tab or minimizing the app
pauses updates and hides room details. When you return to the same dashboard,
it checks for fresh sessions and keeps your filters, even after a connection
error.

The dashboard refreshes about every 15 seconds. Missing servers can mean
missing rooms. An unavailable count is different from zero. The public
lobby summary in other clients only covers public rooms.

In **Calendar**, choose a date in the month grid for that day’s agenda.
On compact calendars, one dot marks a day with one or more events that
match your game filter. Open that day to see them all.
Select an event to see its full details and available actions. Times follow
your device’s time zone. On Android, press Back once to return to the day
and again to see the month. Your date and game filter stay selected.

For a Mario Kart cup, open **Event details** and check whether it says
**Wii U** or **Switch**. The same cup can have a different tournament code
on each console. Choose **Copy Wii U code** or **Copy Switch code** to
copy the digits, or open the cup on **OpenKart** to check its details.
For a Splatoon 3 stage rotation, choose **View OpenSplat schedule**.
These links open in your browser and never join a game for you. Refresh
the schedule if an upcoming event is missing its actions.

Open **Calendar** and pick a game or **All games**. In builds with
game subscriptions, the subscription title shows what you’ll follow.
If it says **Subscribe to all games**, the link covers the whole schedule.
On Android, tap **Subscribe** to see the title. Turn on **15-minute
reminders** if you’d like them, then choose **Copy link**. If your device
blocks copying, select and copy the link yourself.

Paste the link into **Subscribe by URL** in your calendar app. Changing
the filter in Community later leaves your subscription alone. To switch
games, remove the old subscription in your calendar app and add the new
link. Following one game and the whole schedule can give you duplicate alerts.

To follow the whole schedule, choose **Subscribe by URL** in your calendar
app and paste `https://openpak.org/calendar.ics`. For reminders 15 minutes
before future events, use `https://openpak.org/calendar.ics?reminder=15`
instead. Choose just one link to avoid duplicates. Some calendar apps
ignore reminders from subscriptions. Changes and cancellations appear
when your app refreshes the schedule. Check Community for last-minute changes.

On the Community website and in the OpenPak desktop client, select a day
in **Calendar** and expand **Event details** to see both local dates and
times. For events starting in more than 15 minutes, you can select
**Remind me 15 minutes before**. Choose **Download calendar file**, then
open the file in your calendar app and check its reminder settings.
The file is a copy. Check Community for changes and cancellations.

In the Android Community test build, open **Calendar**, choose a day and
tap **Event details**. Check the game, console when available, and start
and end times in your local time zone. Tap **Add to calendar** to choose
a reminder and save the event in your calendar app. You can also cancel
without saving. If the schedule is out of date, retry before adding an
event. Check Community again before playing, as a saved copy won’t pick
up time changes or cancellations.

**Online** counts signed-in players. **In a game** counts players reporting a game, including people in menus or playing solo. A lobby appears only when a connected game server reports an occupied multiplayer room. Some games report activity without providing a lobby feed.

Open **Lobbies → Game servers** to search supported games. Only games with active rooms appear. The game server list refreshes every five seconds while open. Very brief rooms can disappear between checks. The numbers and bar show how many slots are occupied. Expand a public room to see visible friends. Other players occupy anonymous slots. A **Restricted** room can be private, invite-only or protected by a code. Community members can see the game, occupied slots and capacity when the server reports them. Even friends cannot see who is inside through this list. Restricted rooms have no roster, invite code or join action. An unavailable server cannot confirm whether rooms exist.

The desktop **Lobbies** badge counts occupied rooms reported by game servers. Open the list to see when it last checked and how many servers responded. If rooms disappear, the last occupied time tells you when this session last saw one. It does not mean that room is still open.

To organise a game in v0.37.1 or later, open **Lobbies → Community groups → Host lobby**. Choose a console or search the whole game catalogue. Check the console under the game title, select a game, optionally describe the mode, then choose a player limit. Confirm with **Host lobby**. Hosting requires permission to post on that platform. A catalogue listing does not guarantee working online play.

The group is public for up to two hours. Keep private codes out of the description. Expand a card to see available handles, the host and the local closing time. Joining a group helps you coordinate with other players. Join the actual match separately in your game. Choose **Leave lobby** to leave or **Close lobby** to end a group you host.

Posts from blocked players do not trigger unread badges.
**Mark read** shares your progress across devices. Use the **bell** to mute a channel, its category or the whole Community app. Muting suppresses unread badges and Community reminders across devices. Unmuting a category preserves individual channel mutes. Desktop alerts, mobile push preferences and microphone mute are separate controls.

Select an avatar in Friends, DMs, a channel or voice to open a player card. Select **Add friend** on a profile or enter a handle in Friends. You can accept, decline or cancel requests and remove friends. Only friends can start a message. When both friends qualify for the Community pilot, the card also shows up to five recent games and playtime. It leaves out real names and exact session times. OpenVerse posts show handles. Select an avatar to open the corresponding player card. Posts without a verified author are withheld from the app.

On desktop, open **Friends** and switch between **All friends** and **Online**. Search within the selected list and choose a player, or open **DMs → New message** and search by name. You can start a conversation even with an empty inbox. The desktop sidebar stays visible while you browse. Friends, conversations, tickets and reports open on the right. Select a channel to go straight back to chat. In narrow windows, the left rail keeps the channel picker and shortcuts available. The **Help** group has **help** (English), **ayuda** (Spanish) and **ajuda** (Portuguese). Use **Help & tickets** for a private support request.

On desktop, select **+** beside **Games** to search OpenVerse by game or console. Check the communities you want and select **Save**. Use **+** beside **Platforms** to choose your console channels. These choices are saved for your account on this device. Unchecking a shortcut leaves posts intact.

**Platforms** includes ps3, ps4, xbox and xbox-360. For service health checks, open [Status](https://status.openpak.org).

Use the paperclip in a writable Community channel to share one PNG, JPEG, TXT or LOG file per regular message. Use a short filename with letters, numbers, spaces or simple punctuation. The limit is 1 MiB per file and 25 uploads per account in 24 hours. Images are re-encoded and may exceed the limit after processing. Check screenshots and logs for personal information before sending. Members who can read the message can save a copy. Removing a post removes its attachment from chat. Saved copies remain on recipients’ devices.

### Live conversations

Open a DM and use the magnifying glass to search messages loaded in that conversation. Choose **Message actions** beside a timestamp to copy text or quote up to 120 characters. A quote sends a copy of the excerpt. If delivery is unconfirmed, choose **Retry** in the same conversation without changing the text. The app reuses the message identifier to avoid a second copy.

Friends can see a brief typing indicator unless you are Invisible. The indicator sends no draft text. Open chats refresh on live updates and check periodically if the connection drops. Posts made directly on another service may take longer to appear.

### Call a friend or group

In the native app, open a DM or joined group and select the phone icon. Confirm **Start call** or **Join call**. Up to eight people can connect. Select the call strip to see participants and video controls.

While the app is connected, incoming calls show an **Answer** button for 30 seconds. Select the red phone to decline. Answering or declining clears the invitation on your other connected devices. Declining a DM ends the call and tells the caller. Declining a group invitation leaves the group call running. To ignore an invitation without responding, let the banner time out. If you miss it, open the conversation and select the phone to join while the call is active.

On configured mobile builds, enable **Push notifications** in your account to receive an incoming call alert while the app is closed. Open the alert to see call history. If the invitation is still active, select **Answer** to join. Opening a notification never turns on the microphone. Delivery is best effort. If the switch is missing, the build has no push configuration.

An unanswered outgoing call stops after 45 seconds. In a DM, the call ends when the other person hangs up. In a group, use **Leave** when you are finished. Do Not Disturb and group mute suppress incoming alerts.

Open **DMs → Call history** to see up to 50 recent calls from the last 30 days. Choose **Missed** to filter them. Select **Call back** and confirm before the microphone starts. Calls appear when the room closes and only while you have access to the conversation. **Clear history** removes your records across devices. Other people keep their own history.


### Stay in voice while browsing

**Your microphone stays active when you switch pages.** Select the call strip to return to the room, or use its microphone and hang-up buttons. On desktop, closing to the tray mutes the microphone and keeps the call connected. Minimizing keeps your current mute setting. You can unmute or leave from the tray. Signing out ends the call. If disconnected, rejoin from Voice rooms.

**Deafen** turns off incoming voice and mutes your microphone. Select the headphones on the call strip or beside your name. **Undeafen** restores your previous microphone setting. Closing to the tray keeps your microphone muted when you undeafen. Choosing **Unmute** while deafened turns both directions back on.

Before joining a room, open **Voice devices** on desktop or the microphone button in the mobile voice header. Select **Test microphone** and speak. The input meter runs for up to 15 seconds. Choose **Stop test** to finish early. Closing the dialog, putting the app in the background or joining a call also stops the check. If the permission prompt interrupts it, allow microphone access and start the check again. If there is no signal, check your system input and mute switch. On desktop you can select a different microphone and retry.

The call bar shows who is speaking while you browse. It skips disconnected participants and people you silenced or turned down to zero. When nobody is speaking or you deafen, the bar shows the participant count.

Expand a participant’s listening controls to check audio quality. **Ping** shows the round-trip delay and **Jitter** shows variation in audio packet arrival times, both in milliseconds. **Loss** estimates the percentage of incoming audio packets lost since that stream started. Available readings refresh about every two seconds while the controls are open. Some platforms omit readings. The app does not upload these measurements.

Select the sliders beside another participant to change their volume or **Mute for me**. These choices affect only what you hear in this call. Use **Reset listening controls** to return to 100%. Start low if you use headphones.

On desktop, open **Voice devices** (the sliders in the Voice rooms header) to choose a microphone and speakers before joining or switch during a call. A check mark shows your choice. Select **Refresh** after plugging in a headset. Choices last until you quit OpenPak.

If a selected device is unavailable when you join, choose a replacement and rejoin. If you unplug a device during a call, your system may switch to a different one. Check your audio settings before continuing.

On desktop, select **Open mic** at the top of Voice rooms and choose **Push to talk** with F6, F7, F8 or F9. OpenPak remembers the choice on this device. Hold the selected key while the app has focus to speak. Release it to stop. If you switch windows, press the key again after returning. The call strip shows when you are transmitting.

During a connected call, reopen **Voice input mode** and choose **Use during games for this call** to talk while another window has focus. Press the shortcut after switching windows. A single background press stops transmitting after 60 seconds. Release and press again to continue. **Use only in OpenPak**, changing the key, or leaving the call turns off the system shortcut. Mute and deafen still take priority.

Linux uses your desktop's Global Shortcuts prompt — approve or assign the shortcut if asked, and the call strip shows the assigned key when available. OpenPak leaves your desktop settings untouched. On macOS, Input Monitoring permission and standard function keys may be required. On Windows and macOS, avoid choosing a key used by the game. If setup fails, use the key with OpenPak focused.

Mute and deafen take priority. Unmute before pressing the key. Switching back to **Open microphone** during a call leaves you muted until you unmute.

While the desktop window is focused, use **Ctrl+Shift+M** to toggle your microphone and **Ctrl+Shift+D** to deafen or undeafen. Use **⌘** instead of **Ctrl** on Mac. Both controls are also available from the tray during a call.

Open **Voice channels → Voice rooms** to see your current supported game, active public rooms and private code entry. The list refreshes every 20 seconds. Choose **Join room** to talk or **+** to start a public room. Up to eight people can connect. A room disappears from the list when the last person leaves. For an invitation-only conversation, create a code room instead.

### Share video in a call

In the native app, join a voice room and select **Turn on camera**. On desktop, select a webcam and check the private preview. If the picture is wrong, select **Choose another**. Confirm **Share camera** to go live. On a phone, use **Switch camera** on your own video to change lenses during the call. If switching fails, video stops and voice stays connected. Allow camera access if prompted. Joining alone leaves your camera off. Anyone in the room can choose **Watch camera**, including people who join later. Use an invite code if you want to limit the audience.

- Your preview shows how many people have requested video. Select **End video** or the red camera icon in the call strip to stop sharing.
- **Stop watching** closes someone else's video for you. Muting or deafening affects audio only.
- Your camera stays on while you browse OpenPak. Minimizing the desktop window, closing to the tray or putting the app in the background stops video. Turn it back on explicitly when you return.

A video stream uses extra upload bandwidth for each viewer. If the picture stalls, stop video and continue on voice. Participants with an older client can still use voice.

### Expand a camera or shared screen

Select **Expand camera** or **Expand screen** on a video tile to fill the call area. Pinch or scroll to zoom, then drag to pan. **Reset zoom** or Ctrl+0 (Command+0 on Mac) fits the picture again. **Switch video** lists your own broadcasts and the streams you are already watching. Switching keeps those streams connected.

Use **Return to voice room**, Escape or the system Back action to leave the expanded view. **Stop watching** closes only that stream. If the selected stream ends, the room reappears automatically.

### Share your screen

In a desktop voice room, select **Share screen** and choose a window or display. On Wayland, use the system picker. Review the private preview before selecting **Start sharing**. If the picture shows more than you intended, cancel and choose again.

Anyone in the room can select **Watch screen** on desktop or mobile, even if they join later. Camera and screen sharing work independently. Your microphone keeps its existing setting. System audio stays off.

Use the red screen icon in the call strip to stop sharing while browsing. Minimizing or closing to the tray also stops the stream.

For supported Switch games, use the app to join the room associated with your game or enter the code shown on the console. Audio runs on your phone or computer. Only share codes with people you want in the room. Joining or creating a room starts microphone access. Use **Mute** or **Leave** before hiding the window. Closing to the tray can keep a call active.

Community posts, including posts in role-restricted channels,
are screened for moderation. Never post passwords, recovery codes or other
sensitive information. See [Community data use](privacy.md#community-pilot).

On a desktop with a system tray, closing the preview keeps it running.
Right-click the OpenPak icon for Updates, DMs, Help, notification controls and Quit. The desktop window has no extra toolbar.
On a desktop without a tray, closing the window exits. If a channel disappears,
refresh and check your account eligibility. Private channels require the appropriate role.

In policy tests, Pakka warnings appear privately with a case number. Select
**Appeal** to ask a moderator to review one. A third warning in 14 days can
pause Community posting for an hour. Repeated restrictions can extend the
pause to a day. You can still read notices and request help. These test
restrictions do not affect game access or your Discord account.

### Did online play work?

On desktop, open **Game reports** or pick a game under **Games**. In Game reports, filter by **Console**, then choose the device under **Tested on**. **Original hardware** shows each game on its own console. Pick the actual device if you used backward compatibility. Consoles without live or beta games show availability instead of voting buttons. Select a game’s cover or name to open its OpenVerse feed when available. Back returns to your filtered results. Use the thumbs-up or thumbs-down button to vote directly on the tile. Both views update the same vote. Select the game under **OpenVerse** to read its posts inside the desktop app. The mobile app and web account also offer **Did online play work?**. A signed-in OpenVerse community can also link you to
this question. When a game matches, the web form selects a setup for that
game. Check the game, console, device and operating system before voting.

Choose **Worked** or **Didn’t work** after testing online play. You can
change your answer after a fix. Each account contributes one result per
catalogue game, client and operating system across all three clients.
Hardware and Harbor results are counted separately. The counts show player
experience. They do not change the official status or request a new game.

The pilot covers live and beta games for eligible adult accounts. If you
cannot find your game, check the [titles catalogue](https://openpak.org/titles).
Use Help for a problem that needs a reply.

### Members and game activity

The desktop header spans the window. Select **Collapse navigation** beside OpenPak to keep just the icon rail. Use the top button on the rail to expand it again. The **Channels** button opens the full list without changing your layout. Very narrow windows use the rail automatically. Your navigation choice is saved for your account.

Select the people icon to open or hide the right sidebar. You can also close it from the Members heading. Wide desktop windows remember your choice. In smaller windows, close the panel to return to the conversation. The list shows active Community desktop sessions grouped by role. Select an avatar to open a player card.

In **Preferences → Privacy & Presence** or under [openpak.org/account#privacy](https://openpak.org/account#privacy), choose who can see your current game and console or emulator. **Everyone on OpenPak** is enabled by default so rich presence shows what you are playing while you are online. Choose **Friends only** to restrict it or **Nobody (Opt out)** to hide it. Automatic idle, Away and Do not disturb keep active console game rich presence visible when allowed by your visibility setting, while Invisible removes you from the list and hides activity. Changes apply on the next refresh. Recent games on your friend card are separate. When an online member is playing a game that has an OpenVerse game channel, the game label (`Game (Console/Emulator)`) links straight to that game's channel.

### Your sidebar and search

Scroll the entire left sidebar from anywhere over the navigation, including the shortcuts. Scroll down to reach your profile and preferences on small screens. The conversation keeps its own position. Channels, DMs, and subscribed games with unread messages highlight in high-contrast active text with a numeric unread message count badge until opened or marked read.

Select your desktop sidebar avatar to edit your profile or choose Online, Away, Do not disturb or Invisible. Online switches to Away after five minutes without input in the app and returns when you interact. Do not disturb silences alerts. Invisible appears offline to friends. The arrow beside OpenPak collapses the shortcuts including Rules and Status. The app remembers your choice for this account. The microphone button mutes your current or next call. The headset opens voice rooms. The gear opens searchable preferences including password and two-factor authentication. Help and sign-out are on your avatar menu.

Choose **Share post** on an OpenVerse post or reply. Use **Copy link** or find a public channel or game. After a posting access check, the composer opens with a link. Add a note above it, review the destination and select **Post to OpenVerse** to publish. The link identifies the original community and discussion. The source text and attachments are not copied. The native app loads a preview using your own access and hides spoiler text. Tap the card to open the original discussion. If access changes or the source disappears, refresh to update the preview.

In OpenVerse, choose **Search posts** or press Ctrl+F (Command+F on Mac) while the feed has focus. Type a handle or part of a post. Searches stay on your device and skip hidden spoiler text. The counter shows matches on the current page. Move between them with the arrows, Enter or Shift+Enter. **Older** and **Newer** check up to five pages at a time and stop at the first page with matches. Open a discussion to search its loaded replies. Press Escape to close search. For archived chat, choose **Earlier messages** before searching.

Use the magnifying glass in a channel to open search. Move between matches with the arrows, Enter or Shift+Enter. Escape closes search. A plus beside the count means older results are available.

### Rules and network status

**Rules** shows Pakka’s published Discord rules as a dated copy. **Status** opens the [network dashboard](https://status.openpak.org/). Expand a network for individual checks. The native view refreshes every minute while active. A failed refresh labels the last known results.

### Updates

The desktop and mobile apps include an archive of previously published Pakka announcements with their original dates and available pictures. The archive is a snapshot. Later Discord edits do not update it automatically.

Open **Updates** to see announcements reviewed by OpenPak staff. Corrections
and cancellations replace the earlier text under the same announcement.
Check the latest revision before joining an event.

### Public channels on OpenVerse

On desktop, expand **Troubleshooting** for **#help** (English), **#ayuda** (Spanish) or **#ajuda** (Portuguese). Include the game, console or emulator, what you tried and any error code. Keep account issues in private tickets. Never share passwords or sign-in codes.

Choose a language, a troubleshooting room, Bugs, Suggestions or a platform in Community to read its OpenVerse discussions. Check the destination before submitting a public post. Use **Earlier messages** to view the old channel archive without publishing it. Rules and Updates are read-only. Each language community has its own welcome from Pakka. Staff channels, private support tickets, DMs and calls remain separate. Use a private ticket for personal information. Public-facing support replies appear as Pakka. Staff can draft or write these replies. Staff reviewing a linked ticket can see the creator’s current OpenPak handle and avatar. Unlinked tickets use a generic player label in Community. Internal notes stay private.

### Paste a screenshot on desktop

Copy a screenshot, click the message box and press **Ctrl+V** on Linux or Windows, or **Command+V** on Mac. You can also choose **Paste image** in the message box’s context menu. For OpenVerse, open a post or reply editor first.

Review the thumbnail and remove any sensitive details before sending. Pasting stages a PNG in the draft. It does not publish the image. Remove an existing attachment before pasting another. If the clipboard contains only text, the keyboard shortcut pastes text as usual.

If the screenshot is too large, crop it and copy it again. The PNG limit is 1 MiB and 8 million pixels in chat, or 8 MiB and 12 million pixels in OpenVerse. Keep both dimensions at or below 4096 pixels. To share an animated GIF, attach the original file.

### Drag a file into Community on desktop

Drag one local file over a writable conversation and release it when **Drop to attach** appears. Review the attachment and select **Send** when ready. Remove the current attachment before dropping a replacement.

- DMs, private groups and chat channels with a paperclip accept a PNG, JPEG, TXT or LOG file up to 1 MiB. Use a short filename starting with a letter or number.
- For public OpenVerse posts and replies, open the editor first. Drop a GIF, PNG or JPEG up to 8 MiB or an MP4 up to 16 MiB. Add a caption and check the destination before publishing.

If the drag source only provides a link or your system restricts access, use the attachment button to select the original file.

### OpenVerse from desktop

**Games** starts empty and shows only your selected OpenVerse communities. Choose **+** to add games by title or console. Select a saved title to open its feed. If you remove the last title, **+** stays available.

In **Updates**, Pakka’s announcements omit automatic discussion links that lead back to the same post. Links to other destinations remain available.

Close a new post or reply and choose **Save draft**. Open **OpenVerse drafts** from any native feed to resume or delete a draft. The app checks posting access again and keeps replies attached to their original thread. Saving a revision replaces that draft. Publishing or choosing **Discard** removes it. Shared links, spoiler choices and attachments stay with the draft. Keep the original video available and unchanged until you post.

Drafts stay in memory for the current session on this device. You can keep up to 32 OpenVerse drafts with 32 MiB of attachments in total. Sign-out, session replacement or quitting clears them. If you reach a limit, delete another draft or remove the attachment.

Switch between **Latest** and **Popular** or open **Replies** to read a thread. Choose **New post** or **Reply**, check the game and console, then write your message. Select **Spoiler** to hide the text until readers reveal it. **Preview** shows the draft without publishing. Return with **Edit**, or use the filled post button to publish. Closing an unsent draft lets you save it, keep editing or discard it. Posts are public and limited to 280 characters. If prompted, review OpenVerse’s rules before posting and refresh the feed. A read-only account or closed community can still browse when permitted.

### React to a private message

Open **Message actions** on a DM and choose **React**. In private groups the quick choices appear directly in the menu. Use **More emoji** to search. You can also tap the plus beside existing reactions to open the picker. On the website, choose a quick reaction or paste a single emoji and choose **Add reaction**.

Each message can have up to 20 distinct emoji. At that limit you can still join an existing reaction. The count shows how many people chose it. Select your highlighted reaction again to remove just that one. On the website use **Remove** beside your emoji. Older DM clients may show only one reaction per person and replace all your choices if you react from them.

### Insert emoji

Select the smiley beside a new DM, group message, channel message or OpenVerse draft. Browse categories, search by English name or paste an emoji into search. For skin tone variants, try `thumbs up medium`. Select a result to replace the current selection or insert it at the cursor. You can review your message before sending.

On a keyboard, Ctrl+Shift+E (Command+Shift+E on Mac) opens the picker. You can also type `:joy` or `:gamepad` at the start of a message or after a space. Use ↑ and ↓ to choose a suggestion, Enter or Tab to insert it and Escape to dismiss suggestions.

The native picker searches offline. **Recent** keeps up to 24 choices in memory for the current session. Newer emoji may need updated system fonts. Some emoji use several characters, so a choice that exceeds the message limit leaves your draft unchanged. DM and private group reactions use this catalog too.

### Format a Community message

In the native app, select text in a DM, group, channel message or OpenVerse draft and open the selection menu. Look under **More** if space is tight. The formatting marks count towards the message limit.

On a keyboard, select text and hold Ctrl (Command on Mac). Press **B** for bold, **I** for italic, **U** for underline, **E** for code, **Shift+X** for strikethrough or **Shift+S** for a spoiler. You can also type `**bold**`, `*italic*`, `__underline__`, `~~strike~~` or `||spoiler||`. Begin a line with `> ` for a quote, `- ` for a bullet or `# ` for a heading.

Select **[spoiler]** to reveal one passage and **[hide]** to cover it again. Inline spoilers are a display preference. The original text remains available when copying or editing a message, and other clients may show it in full. Use the OpenVerse spoiler switch to cover an entire post and its media.

Select a web link to check its destination before opening it. Inline images from external sites are never loaded by the message renderer. OpenVerse omits automatic link cards for messages containing inline spoiler markers or backticks.

### Community mentions

Type `@` at the start of a message or after a space to see suggestions. Keep typing to filter. Tap a suggestion or use ↑ and ↓, then Enter or Tab to insert it. Escape dismisses the suggestions. Check your message before sending.

- **Tagging players (`@openpakid`):** Any member can tag another player by their OpenPak handle in Community channels, OpenVerse game communities, DMs, and private groups. In DMs and private groups the picker lists current participants. In public channels and OpenVerse it suggests active members, friends, and visible post authors.
- **Broadcast and sidebar tags (`@everyone`, `@game`, `@platform`, `@channel`) — staff and Pakka only:** Only OpenPak staff and official Pakka posts trigger `@everyone` (every eligible member with access to the room), game tags such as `@mk8d` or `@ssbu` (every eligible member with that game on their sidebar), platform tags such as `@switch` or `@wii-u` (every eligible member with that platform channel on their sidebar), and community channel tags such as `@staff`, `@development`, or `@bugs`. Regular accounts still send normal text, trigger no broadcast alerts, and do not see broadcast options in the `@` picker.

The first five distinct `@openpakid` handles are checked per message (and staff/Pakka posts check up to five broadcast targets). Mentioning someone never bypasses channel access or block settings. Selecting a clickable mention pill in a message opens the player's profile card, jumps to the tagged game's OpenVerse community, or opens the tagged channel.

Choose **Mentions** (`@`) in the top bar (or sidebar) to open your inbox and select **Unread** to filter. New mentions arriving while you are connected trigger an in-app alert banner (and desktop notification when the window is in the background, unless Do Not Disturb or notifications are off). Each card notes why you were alerted (direct tag, `@everyone`, or a sidebar game/platform tag). Open an entry to jump directly to the tagged DM, group message, Community channel, OpenVerse post, or official announcement. Spoiler previews stay hidden. The single check marks one item read and the double check marks the displayed page. Read state follows your account.

The inbox covers up to 30 days of new Community posts, replies, DMs, private group messages, and official Pakka announcements sent through the website service. Direct posts made solely on the OpenVerse website and console messages remain outside this inbox. Delivery is best effort. If access changes, some pages may have fewer than ten entries. Choose **Load more mentions** (or **Older**) to continue.

In a private conversation, type a member’s `@openpakid`. Only current participants can receive a mention. Open it to see the tagged message and earlier context. Marking a mention read does not mark newer messages read. Editing out the handle, deleting the message or losing access hides the preview on refresh.

### React to an OpenVerse post

Choose **Add reaction** below an OpenVerse post or reply to search for emoji. On the OpenVerse website, paste one emoji. Select an existing reaction to join it or select your own to remove it. Each post or reply can have 20 different emoji plus the original heart. Select the heart below a post or reply to react. Select it again to remove your heart. The app and website share the same count. You can react in **Updates** without starting a thread. In read-only feeds, **View discussion** appears only when there are existing replies.

### Report an OpenVerse post or reply

Select the flag on another member’s post or reply. Choose a reason, add up to 280 characters of context if needed, then send the report. You can also report in read-only channels such as Updates when your account can react there.

OpenVerse moderators receive your report with your account identity. Your note stays out of the conversation. Reporting does not automatically remove the post or penalize its author. If sending fails, keep the dialog open to retry with the same note.

### Delete your own OpenVerse post or reply

In a writable Community feed, select the trash icon on your own post or reply and confirm **Delete**. Choose **Cancel** to keep it. Deleting a reply leaves the rest of the discussion open. Removing the original post makes its discussion unavailable in Community. Other people's replies are not yours to erase.

After refresh, links to the removed item show **Original unavailable**. Deleting a post cannot recall copies someone saved or text they quoted. If you see **Deletion unconfirmed**, check the refreshed discussion before retrying.

### Share a video on OpenVerse

Choose **New post** or **Reply**, add a caption and select **Add video, GIF or photo** in the app or **Photo, GIF or video** on the website. Attach one MP4 up to 16 MiB and 60 seconds. Use H.264 video up to 1920 × 1080 (portrait also works) and optional AAC audio. Trim or export a smaller copy if needed.

These clips are public. Check the recording for voices, friend codes and notifications before posting. Mark spoilers before publishing. Select **Play video** or the website player to watch. Console feeds that only support text show the caption. Linux playback requires libmpv.

### Share GIFs, photos and links

Choose the same attachment button to add one animated GIF, PNG or JPEG up to 8 MiB instead of a video. Include a short caption. If a GIF is too large, shorten it or reduce its dimensions. The limit is 180 frames and 32 million pixels across the full animation. Still images support up to 12 million pixels.

Paste a full HTTP or HTTPS link in your message. The first eligible link gets a clickable card with the destination and a label based on the URL. OpenVerse builds this locally without contacting the destination. Check the domain before opening a link.

### Discuss an event on OpenVerse

On the website, choose **Share to OpenVerse** on a supported
event and check the public game destination. **Open composer** starts a
new draft with the cup link or the rotation time and schedule. Write your
own text, mark spoilers if needed and review before posting. Opening the
draft shares no messages, room codes or player lists. Close it to cancel.

### Channels and pilot builds

Choose **Follow** to move a channel toward the top of your list. **Search**
looks through the selected channel. Choose **Older messages** to go back
and **Latest** to return. Your access is checked again on every request.
If slow mode is on, wait the displayed number of seconds between posts.
A moderator can see how many posts still await screening.

The pilot builds are for testing. Android test APKs use a temporary key.
Keep your existing signed installation if you rely on updates. The unsigned
iOS bundle requires developer signing. Desktop packages are available for Linux, Windows and macOS.
Extract the complete archive before launching. On Linux, run `openpak-community` from the extracted folder (system tray support requires a desktop tray). On Windows,
run `openpak-community.exe`. The macOS package supports Apple silicon and Intel.
Use the channel list on the left, or the menu button in a narrow window.
Game sites open in your default browser. Sign-in, channels, messages and
game reports run in the app.

### Cups, rotations and reminders

On desktop, open **Calendar** for a full month. The number beside a date counts its events. Select the day to see them in local time. Stage rotations list modes, rules and stage numbers. Look for Splatfests on the battle dates. Big Run, Eggstra Work, individual Challenge sessions, ARMS Party Crash, Tetris 99 Maximus Cups and timed Pokémon Tera Raids appear when their services publish a schedule. Calendar times follow your device. A Splatfest halftime marked UTC stays in UTC. Choose an event to see the schedule, game cover and available actions. Back returns to the day, then to the month. A multi-day cup appears on each day it runs. Select **Today** to return to the current date. The desktop Updates feed keeps announcements separate from live rotations.

When the organiser enables the game feeds, the schedule shows separate
Wii U and Switch cups and Splatoon 3 rotations. Check the game, local time
and code. **Remind me** saves a reminder across devices. While Community is
open, a live reminder appears even in other channels unless you muted the game
channel. This feature does not send a background push notification.

**Find players** opens the game channel. During the event choose **Plan a
room**, check your four-player invitation, then send. Rooms close at
the event end or after two hours, whichever comes first. If a source goes
offline, use the game site to check the schedule. Joining a room never
launches a game.

If delivery is unconfirmed, reconnect and check access before retrying.
Resending the unchanged draft retries the same message. Editing starts
a new one. Losing channel access clears the draft.

### Desktop release updates

Download the matching OpenPak Community package for your operating system and processor from [OpenPak releases](https://github.com/openpak/app/releases/latest): `.AppImage`, `.deb`, or `.tar.gz` on Linux (x64/ARM64), `.exe` installer or `.zip` on Windows (x64/ARM64), and `.dmg` or `.zip` on macOS (Intel x64 or Apple Silicon ARM64). Earlier desktop ZIP installations need a one-time switch to the current desktop package.

The desktop app checks for newer stable versions on GitHub Releases hourly while running (no GitHub account required). It downloads the matching package for your computer and verifies the download before preparing the update.

Use **Preferences → App updates** to check manually, toggle automatic downloads, or install a downloaded update. Save drafts and leave any voice call before choosing **Install & restart**. Closing to the system tray keeps the current version running until you quit or restart.

Signed Android releases offer updates separately and require installation approval. Test APKs use a temporary key. An unsigned iOS package cannot be installed directly.
