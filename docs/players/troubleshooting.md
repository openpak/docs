# Troubleshooting

Start with the basics, then look up your error code below.

If you use support chat on the website or in the Community app, include the exact error
and what you’ve already tried. In longer chats, older messages may be shortened for the
next reply. If a guide doesn’t help, reply to your ticket so staff can review it.
Never share passwords or sign-in codes.

## First checks (diagnose the failing stage)

Walk through these stages in order before filing a report — they tell you which layer failed
without needing server logs:

1. **Service status:** Check [status.openpak.org](https://status.openpak.org) to rule out an outage.
2. **Reboot:** Consoles read their network setup only at boot. After installing, re-applying or
   switching networks, reboot.
3. **Supported client & firmware:** Verify Switch firmware (`23.0.0`, `23.0.1`, `23.5.0` or `23.6.0`),
   [matching hekate and Atmosphère builds](setup/switch.md#what-you-need) and the latest OpenPak Switch Patcher (or latest Harbor release).
4. **Account link:** Confirm your console/emulator appears under **Linked platforms** at
   [openpak.org/account](https://openpak.org/account).
5. **Latest game version & server state:** OpenPak refuses outdated games (`2124-3001`), and
   *Requestable* / *Research* titles on [openpak.org/titles](https://openpak.org/titles) are not
   supported alpha games yet.
6. **NAT & network rules:** Reapply OpenPak with the latest Switch Patcher and reboot. Never run
   two network-switching tools on one console. Strict NAT / CGNAT can block direct peer-to-peer
   connections in games without relay fallback.

## Diablo II: Resurrected on Switch

Press **X** on the character screen to choose your hero. If several
heroes share a name, look for a number after the name, such as
**Kord-2**. The number appears only on the character screen. Your
hero keeps the original name in the game. Numbers can change when
you create or delete heroes. Check your equipment in a private game
before moving items or deleting a character if you’re unsure.

If two friends invite you at once, accepting one invitation clears the
others. To switch parties, leave your current party and ask the other
friend to invite you again.

If your only teammate leaves or disconnects, you can accept a new
invitation right away, even if you were in different areas. A party
with at least two players left stays together. If your invitation
disappears when someone leaves, ask a friend to send a new one.

**Hardcore deaths are permanent.** A fallen Hardcore character stays on the
character list and can no longer join games. Use a regular character to test
combat or report a problem.

If your regular character reaches zero life, watch for **Continue**.
Your life orb should stay empty until you return to town. If the prompt
never appears, wait about ten seconds for the automatic return. If you
stay in place or the orb refills before you return, tell us where the
last hit landed and whether you just gained a level, finished a quest
or moved an item. If a friend was nearby, include where they saw you fall.

If stretched shapes block your view in Harbor after you leave or join a
game, try a Harbor build with the Diablo II graphics fix. It applies
automatically in both offline and online games. You can leave remastered
graphics on.

On older builds, hold **ZL** and press **Minus** during play to switch to
legacy graphics. You may need to repeat this after joining another game.
Character selection may still look distorted. If only the menus and health
bar appear against a black screen, save and exit. On desktop, close the
game, switch from **OpenGL** to **Vulkan** and reopen it.

If Harbor hangs when you quit from character selection, close the game
first. Choose **Save and Exit** during play. Once your character list
appears, press **HOME**, highlight Diablo II, press **X** and choose
**Close**. Wait for **Playing** to disappear from the game tile before
quitting Harbor.

If you die or travel to another area while moving an item, check its
original slot. If it’s missing, check the ground before leaving the game.
Hold **L** to show nearby item names. Move until the name turns blue,
then press **A** to pick up the item. This also helps when a waypoint
is selected instead.

To drop a stack of arrows or a Tome of Town Portal, highlight it in
your backpack and press **Y**. Close the inventory and hold **L** to
find it. After picking it up, highlight it in your backpack to check
the number of arrows or scrolls. You can also press **Y** to drop
equipped arrows or a stack you’re holding on the cursor.

If someone picks up an item and drops it again, select its new ground
label. A selection at the old spot won’t follow it. Put down anything
you’re holding before picking up another item on the cursor. If your
backpack is full, you can still hold one item. Check the cursor after
changing areas or rejoining. A normal potion pickup can still use a
free belt slot.

If you return to the character list unexpectedly and can’t rejoin,
close the game completely. Wait 30 seconds, then reopen it and try
the same character. A previous game can keep your character busy for
up to two minutes if the connection stays open. If the problem repeats,
include the time, the area and whether you saw a loading screen.

If your character snaps back near a wall or doorway, move onto open
ground and try again. If it keeps happening, include the area name,
a map screenshot and the direction you were moving in your report.

Cold attacks and enemy auras can slow your movement and swings. If
your character still looks slowed after the effect wears off, tell us
whether you crossed into another area or gained a level while slowed.
If a friend was nearby, ask whether they saw the same change in speed.

Enemies can attack as soon as you enter an area. If you lose life
before you see a swing or hear an attack, mention how you entered,
which area you reached and whether the hit killed your character.
A short clip starting before the area change helps.

When you return to an area in the same game, surviving monsters
should still be there. Some regain health while you're away. Bodies
can decay, and shamans can raise fallen allies. Starting a new game
repopulates the area. If the entire group returns in the same game,
include the area name and how long you were away in your report.

Distant groups can stay still while nearby enemies chase you. If a
whole group freezes, move a little closer on open ground and watch
whether anyone turns or attacks. If you report it, mention whether
you could still hear the monsters and whether your health changed.

Large monsters need more room to turn and may take a longer route
around a doorway. If your companion stops following you, move into
open ground and check whether they catch up.

If an area is too crowded for your companions to enter with you,
wait for space to clear and try again. When pushing enemies back,
remember that a wall or a tight corner can stop them.

If you’re playing with friends or companions, a monster may turn toward
you when a wall blocks its view of someone closer. If a monster stays
still after you return to an area, mention who was on each side of the
wall and whether anyone could see it attack.

When you sidestep, a monster taking a long way around a barrier should
keep moving. An enemy may leave your screen and come back around the
other side of a wall. A monster can turn back briefly when another
enemy blocks its path. If it keeps pacing between the same two spots
while you stand still, try moving to one side. Include a screenshot
with the map open and tell us whether it followed you when the way
cleared.
Quill Rats may back away between shots. If one keeps stepping behind
cover and straight back out, include the obstacle in the screenshot.

In a narrow passage, monsters moving in a line may step forward one
after another. If several jump ahead together, mention whether you also
saw a pause in attacks or item pickups.

In crowded passages, a Zombie can circle the pack to reach you after
you stop moving. If every route is blocked, it may wait for an opening.
If it stays still after the way clears, include its name and location
in your report.
If a monster appears inside a wall, include a screenshot with the map
open and tell us whether it could move or attack when you approached.
For newly hatched maggots, mention whether you saw the egg hatch.

A friend can stay on the party list when they’re too far away to see.
If you lose sight of each other, meet at the same waypoint in the same
area. If only one of you can see the other, tell us who used the waypoint
and whether the missing character appeared after taking a few steps.

If a friend’s character stays on screen after they leave the game,
check whether their name is still on the party list. When reporting
the problem, mention if you were loading an area or moving items in
your stash when they left.

If a friend appears to jump ahead or walk through a wall, compare
where you each see their character on the map. Tell us whether they
were using the stick, approaching an enemy or walking to pick up loot.
Mention any doorway or area boundary they crossed.

If it happens when they turn around, try a short walk in town. Have
your friend turn back halfway and stop beside you. Check whether
their character keeps going, snaps back or continues walking in place.
If possible, record the same turn from both screens and include the
time of the test with your report.

If monsters stop moving, check whether another player in your game
can still move and fight. Mention whether the pause started after
picking up loot, using a waypoint, moving items in the shared stash
or completing a quest. A shared stash transfer can take a moment to
save. Wait for the item or balance to update before trying again.

If the game disconnects during play, include the time zone, the area
and what you were doing just before it happened. If you were moving an
item, check your backpack and stash after you rejoin. Tell us where
you last saw the item and whether it was still there after you returned.

If the host disconnects before anyone gets in, the game disappears
from the list. Ask the host to create it again. If someone has already
joined, they can keep playing when the host disconnects.

When several people join at once, you may have to wait a few seconds.
Stay connected while your character loads. The next player may need to
wait until your game responds. If you cancel or disconnect while waiting,
you lose your place. If joining fails after someone cancels, disconnects
or gets stuck on the loading screen, wait 30 seconds and try again. This
can happen even if the other player was joining a different game.

Your character and equipment load together when you join a game in
progress. Your friends can keep moving between areas while you load.
If items or nearby enemies still appear to be missing, include the area
name and whether someone was joining or travelling when you report it.

Finish leaving your previous game before using the same
character in another game. If two people are joining from the same network,
let the first player enter the game before the second player joins.

If you can’t join a friend by name, check that you have the same game
update and matching Classic or Expansion, Hardcore, and Ladder settings.
Choose a difficulty both characters have unlocked. If the host set a level
limit, check how far apart your characters were in level when the host
started the game.

When a Ladder season ends, you can keep playing your character in
non-Ladder games. Your gear and Hardcore status stay the same. Create
a new Ladder character to join friends in the current season or use
Ladder-only recipes.

Club rankings only show up for registered members. If your club list
is empty, check that your club has registered your account and that
someone in the club has a character on the selected Ladder board.

While Blizzard is cooling down, you can still cast Frozen Orb. Trying
Blizzard again too early won’t spend mana or restart its timer. You can
summon up to six Hydras. Summoning another replaces the oldest one.

Hurricane and Armageddon follow you. You can keep both active at once.
Hurricane chills nearby enemies in pulses. Armageddon drops rocks near
you, but once a rock starts falling it lands at that spot about a second
later. Recasting either spell restarts its timer.

Thunder Storm takes a moment to strike. It hits one nearby enemy at a
time and cycles through the available targets. Recasting it too often
can delay the first strike.

Open Wounds makes a monster bleed for eight seconds. Another successful
hit with Open Wounds refreshes the timer. Poison can hurt the same monster
while it bleeds. If you rely on Prevent Monster Heal, land a damaging hit
yourself. Your hireling can cause bleeding but can’t apply Prevent Monster
Heal.

If your character starts walking toward a moving enemy, they can
change direction to follow it. If the enemy dies or goes out of view,
select another target. Move the stick to take control of the walk.

Moving the stick also cancels a trip to pick up loot.
If you select another item while walking toward loot, your character
stops following the first item. Changing direction or teleporting also
cancels the walk. Select the original item again if you still want it.

To drop an item from your backpack, highlight it and tap **Y** when
you see **Drop**. Close your inventory and look near your feet. To get
it back, select its name and press **A**. The pickup sound can be very
brief. For a tome, check the scroll count in your backpack before you
leave the game.

If you’re already holding an item from your backpack, personal stash
or Horadric Cube, tap **Y** when **Drop** appears. If the item stays
on the cursor, put it back in its original space and try again.
Empty the Cube before dropping the Cube itself.

If you sell an item you’re holding, it may briefly appear back in your
backpack before it disappears. Check your gold total to confirm the sale.
You may see the same brief return when you place the Horadric Staff in
its holder. Check whether the entrance to Duriel’s chamber opened.

When you select loot from a distance, give your character time to walk
within reach. A cold hit can slow the walk. Moving the stick cancels
the pickup, so select the item again if you change direction.
Check your belt, backpack, gold total or tome count to see where the
pickup went. If the item stays on the ground, make space and select it again.

Some groups have a tougher leader and several followers. Others
have two to four Champions. Expect more experience for defeating
these monsters. In the Throne of Destruction, clear the followers
as well as the leader to advance to the next wave.

In the Forgotten Tower, look for the Countess on the fifth floor.
Defeating another Unique rogue won’t finish the quest. In Travincal,
defeat Ismail Vilehand, Geleb Flamefinger and Toorc Icefist. Ismail
and Toorc can look alike, so check both names.

If a corpse skill fails, select a fresh body. Raising a skeleton, exploding
a corpse or placing a Grim Ward uses up that body. Selecting a body that
is already gone costs no mana. Revive also skips bosses, Champions and
Unique monsters. Revived monsters last up to three minutes. At your
summon limit, the next successful Revive replaces the oldest one.

Some members of the Reanimated Horde can rise again while you’re
nearby. Using the corpse first prevents that. If one gets back up on
its own, you have a brief moment to step aside before it can charge.
Defeating it again can earn you more experience and loot. Frozen
monsters that shatter leave no usable body. Slain Monsters Rest in
Peace also prevents corpse use on a killing weapon hit.

Council Members can heal each other and summon three-headed Hydras.
Move away from the heads or put a wall between you and their fire.
Separating a wounded enemy from its healer can interrupt the next heal.

In Act V, Overseers can send a healing spell toward a wounded ally.
Watch for Minions that speed up or turn into explosive attackers
after a whip strike.

In the Chaos Sanctuary, open all five seals and defeat Infector of
Souls, Lord De Seis and the Grand Vizier of Chaos. You can do this
in any order. When the remaining monsters fall, head back to the
center. Diablo takes about ten seconds to appear.

An Aura Enchanted leader can strengthen nearby monsters or weaken
your defenses. If your resistances drop or you take damage between
attacks, back away from the leader to get out of range. Defeating
the leader also ends its aura.

Some Unique monsters can teleport away when badly hurt. Ranged
leaders can also escape when you get close. A wounded leader may
recover some life when it teleports. If an entire pack keeps jumping
or stops attacking, that still points to a problem.

Knockback can change a monster’s direction mid-step. Two quick hits
can push it in different directions. If it skips across the ground,
start your clip a few seconds before the first hit so we can see
whether it was following another monster. Keep recording through
its next swing, especially if it seems to hit you from too far away.
Mention whether other players saw the same jump.

A leader with Multiple Shots can fire three projectiles at once.
Leave room to dodge to either side. You may only see the middle
shot on screen.

Give Fire Enchanted and Cold Enchanted leaders room before the
final blow. Fire Enchanted leaders explode at close range. Cold
Enchanted leaders release a wider ring that can chill you and
your companions. Lightning Enchanted leaders send bolts out when
hit. You may take damage even if the effect is hard to see.

Extra Fast packs can close the gap quickly. Extra Strong packs
hit harder, and a Cursed leader can make you take more physical
damage. Mana Burn can empty your mana and heal the attacker.
In Nightmare and Hell, even followers can drain mana or deal
bonus elemental damage.

Check the name above a monster’s health bar for warnings about
Champion and Unique monsters. Some names or bonuses may still
be missing. If you see the same leader again after moving away,
its bonuses should stay the same.

Ghostly Champions can chill you with melee attacks and projectiles.
Cold Resistance reduces both the damage and the time you spend
slowed. Half Freeze Duration shortens the chill. Cannot Be Frozen
prevents the chill, but you still take cold damage.

Some monsters can deal elemental damage with a melee hit. A
critical hit can also double the damage before your defenses
apply. Watch for poison after a hit, even if you have moved away.

Chill slows some monsters less on higher difficulties. For example,
a chilled zombie can close the gap faster in Hell than in Normal.

Monsters can arrive in groups. A wall may protect you while a
shaman or a fire trap still has a clear shot at a teammate. Your
own sentries can also fire at another enemy when the closest one
is behind cover.

Red portals opened with the Horadric Cube can still lead into a
crowd. Be ready to fight or use the return portal when you arrive.

Diablo can sustain a lightning attack, send a ring of fire out in
all directions, or leave burning ground behind a moving flame. Move
out of the trail even after the flame passes. If Bone Prison traps
you, attack a section to open a way out. Watch for falling rocks
around Uber Diablo.

The Summoner can cast Fire Wall across your path in the Arcane
Sanctuary. Step out of the flames instead of running along them.
If you close in, watch for Frost Nova. He can also weaken your attacks.

Maggot larvae can circle before they bite. Flying scimitars can
knock you back if you stay within reach during their swing.

Andariel and Lilith spray poison in a fan. Move sideways as the
spray starts and keep an antidote handy. Their single poison bolts
can leave you poisoned for longer.

Izual can slow you with Frost Nova and follow up with several swings.
Uber Izual can also teleport and return a cold bolt when a ranged
attack damages him while Chilling Armor is active.

In the Throne of Destruction, move close to Baal and clear the
monsters around his throne. You can leave enemies in the entrance
corridor. If the next wave doesn’t appear, check for stragglers
near the throne and move back into the room. After the fifth wave,
wait for Baal to leave, then use the portal behind his throne to
enter the Worldstone Chamber.

In Worldstone Keep levels 1–3, Baal can strike with lightning or
poison if you stand still for too long. Move away from the spot
where the attack started. For a longer break, return to town.

On the Arreat Summit, step out of the path of Whirlwind and move
away from the landing spot when an Ancient leaps. The axe thrower
can also raise the group's defense with Shout. Opening a town portal
resets the fight.

Catapults can hit you in the Bloody Foothills, Frigid Highlands,
Arreat Plateau and Frozen Tundra. Move away from the landing spot
as soon as you see a shell falling. Watch for lightning, fire spikes,
ice, poison clouds and burning ground. Destroying a catapult stops
it from firing again, but shells already in the air still land.

Barbarians in the Bloody Foothills fight on your side. They stay
on the battlefield when you leave. In the Frigid Highlands, Arreat
Plateau and Frozen Tundra, watch for Imps breathing fire from towers.
Destroy the tower to bring the Imp down. Break barricades to get
through and destroy Imp huts to stop reinforcements.

Siege Beasts can charge in a straight line. Step sideways to dodge,
and keep your distance when they stomp. If an Imp climbs aboard,
watch the basket as the beast charges or changes direction. The Imp
can breathe fire while riding. Attack the beast first. You can target
the Imp again once it lands.

Putrid Defilers can infect nearby monsters. A Pain Worm can emerge
when you kill an infected monster, even if the Defiler is already dead.
If the body is surrounded, the worm can appear later when space opens up.

If a character has more than 32,767 life, mana or stamina, the display
can stop at that number. The server keeps the full value.

Vulture Demons fly out of reach when they circle overhead. Wait for
them to land before attacking. A wounded bird may take off again.

Blood Hawks circle, swoop in for a hit and pull away. If more keep
appearing, look for a nearby nest and destroy it.

In Kurast, wounded Zealots may run away. Once you break the Compelling
Orb, they try to escape from you and your companions even at full health.
If one is cornered, stepping aside can give it room to flee.

Sand Leapers can jump over other monsters to close the gap. A weapon
hit can knock one back. Freezing it keeps it in place.

Gloams and Burning Souls can fade from view between attacks. Area
attacks can still hit them. Keep some distance from your party and
companions to give their lightning fewer targets to jump to. Their
close-range attacks can drain mana.

When a Death Mauler digs, move away from the spot where you were
standing. The spikes come up after a delay and can still hurt you
even if you kill the monster after it launches the attack.

Frozen Horrors can breathe ice that slows you down. Venom Lords and
Fetish Shamans can breathe fire. Stun the attacker or move behind a
wall to stop the stream. Watch out for blasts already on their way.

In the Catacombs, healthy Afflicted close in for a melee attack on Normal.
Once wounded, they can shoot from a distance. On Nightmare and Hell,
they can shoot even at full health. Wounded Dune Beasts can retreat
and recover faster until you close the gap.

Bone Armor absorbs physical damage until it breaks. Recasting it
restores the protection. Elemental damage still gets through, so
watch out for Doom Knights, Abyss Knights and Horror Archers.
The extra damage on their attacks can change from hit to hit.
Abyss Knights can also protect themselves with Bone Armor.

Corrupt Rogues and spear fighters can run after you, then slow to a
walk as they close in. Some spear fighters can jab three times in a
row. Moving out of reach can interrupt the remaining strikes.

Blunderbores can stun you and knock you back with Smite. Duriel and
Baal’s Minions of Destruction can do this too. If you see a Blunderbore
start a swing, moving out of reach before impact can save you from
the hit. Duriel can also strike three times in quick succession.

Fetishes can strike several times, run away and come back for another
attack. Wounded Bat Demons can pull back and rest to recover health.
Moving close interrupts their rest. Watch for lightning when they attack.

Regurgitators can eat fallen monsters to heal and spit their remains
at you. Once a body has been eaten, you can no longer use it for
Revive or Corpse Explosion.

Skeletons and zombies can vary their swings. Some skeletons deal
lightning damage with only one of their attacks. A brief pause before
a Wraith approaches is normal. If an enemy stays motionless even
when you move close, include the area and difficulty in your report.

Wraiths, maggot larvae and Frozen Horrors can chase you. A nest
stays in place and can release more enemies while you fight nearby.
Destroy maggot eggs before they hatch to prevent more larvae.

Blood Raven can call up zombies in the Burial Grounds even when
there are no bodies nearby. Watch for more undead while dodging
her arrows. Greater Mummies can heal wounded undead and raise the
dead. Fetish Shamans can bring back their fighters and blowgun
allies. Take out the caster first if the group keeps returning.
If a skeleton or Fetish comes back already standing or starts moving
before it finishes getting up, include the caster and the fallen
enemy in the same clip if you can.

In the Cold Plains, check the camps for Fallen and their shamans.
If a camp looks empty or the monsters stay still as you approach,
include the difficulty and a screenshot of the map in your report.

Look for a Fallen Shaman if defeated Fallen keep getting back up.
A revived Fallen needs room to stand near its body. If the nearest
body is crowded, the shaman can raise another Fallen first and come
back to the closer one when space opens up.

If a shaman comes into view near a body, watch whether it starts
casting before the Fallen gets up. If the Fallen appears twice or
gets up without a cast, try to include both enemies in your clip.
Watch the Fallen during the brief pause before its first swing.
Tell us if it appeared standing without getting up, hit you as it
appeared, or made no sound during the spell.

A shaman can back away when you get close and stop to throw
firebolts. If it keeps pacing between the same two spots, try
standing still for a few seconds and capture whether it casts
a spell. Killing a raised Fallen again gives no extra experience
or loot.

In Act II, take out Greater Mummies before fighting the skeletons and
zombies nearby. Otherwise the mummies can raise them again.

Check the gate as you leave the Rogue Encampment. Fallen can be
waiting just outside. If you lose life before you see them, include
the moment you cross the gate and the first hit in your clip.

Fallen sometimes pause between swings, even at close range. They
attack more often on Nightmare and Hell. If a whole group stops
moving, note whether you can still take damage and pick up loot.

On open ground, Fallen can spread out as they approach. In a narrow
gap, they may pause in turn as each one moves out of the way.

If a Fallen keeps jumping forward or hits you from far away, record
the chase through the first swing. Keep your life orb and the front
of the pack in view so we can see whether the ones behind catch up
all at once. If you slowed the monster, mention whether the jumps
continued after the effect wore off.

Fallen can scatter when a nearby monster dies. They can come back to
attack while the body is still there. Another death can make them
scatter again. If one keeps pacing between the same two spots, try
to include the first kill in your clip.

Some wounded enemies try to get away. Watch for them to sidestep along a wall or fight
back when cornered. If one stands still in the open, mention any cold
or fear effects in your report.

If a ranged enemy pauses after firing, it may be waiting for its next
shot. If it pauses after every step without firing, try backing away
across open ground. Include the enemy type and whether it eventually
fires in your report.

If an enemy stops behind a wall or a crowded doorway, move into open
ground. If it still won’t approach or jumps across the screen, include the
area name and a short clip showing the ground between you in your report.

If the game stops responding and disconnects you, start or join a new game
with the same character. Check your inventory before continuing. Progress
since the last save may be lost.

You can keep moving while the game saves a pickup or a change to your
backpack. Dropping an item or moving it to Shared can still take time.
Wait for the game to respond before repeating a drop or transfer.
If the delay returns, include the time and time zone, what you were
doing, and whether other players could still move in your report.

If only one character fails to enter a game, keep that character and
report its name and the last time you played successfully. If two saved
items occupy the same equipment slot or a saved item won’t fit anywhere
on its page, the game stops loading to protect your original save.

If you die while using a waypoint or spending points, wait until you’re
back in town before trying again. Requests that reach the game after
death won’t move your hero or spend your points.

In a regular game, use the prompt to return to town after death. If the
prompt never appears, wait about ten seconds for the game to bring you back
automatically. This does not apply to Hardcore. Your equipped gear stays with
your body. Walk right up to it to put your gear back on automatically. If you
can't reach it, use **Save and Exit** and rejoin with the same character. This
only recovers equipped gear. Items you dropped on the ground stay in that game.

If you see a standing copy of your hero where you died, tell us whether
walking up to it restored your gear. Include a screenshot with both
characters and your life orb if you can.

If the death prompt appears again while you still have life, check
whether it happened as you approached your body. Include the area name
and your life total in your report. Monsters can still hit you while
the prompt is open.

In a regular online game, dying to a monster costs a percentage of the
gold you carry and keep in your personal stash. The percentage equals
your level, up to 20%. You pay from your pockets first. Any gold still
in your pockets falls where you died. Shared gold is unaffected.

In Nightmare you also lose 5% of the experience needed to go from your
current level to the next. In Hell you lose 10%. You can’t lose a level.
With an expansion character, recover your body in the same game to get
back 75% of the experience you lost. **Save and Exit** gives up that
chance.

If attacks feel weak after you die, recover your gear first. Check that your
weapon matches the mastery you learned. A Barbarian with Sword Mastery, for
example, loses that bonus when switching to an axe. For an Assassin’s Weapon
Block to work, equip a claw in each hand and stand still.

If you can select a monster but your melee attack won’t start, move
closer. A long sword can reach a Fallen from farther away than a dirk.
Larger enemies are easier to reach. An enemy moving toward you can
also come within reach a little sooner. If it turns away, step closer
before swinging again. When you carry two weapons, the weapon above
your gloves determines how far both hands can strike.

A hard hit can briefly interrupt movement, attacks and spellcasting.
While stunned, even a small hit can interrupt you again. You can still
drop items during recovery. Faster Hit Recovery on your gear can shorten
the pause. The amount needed to save a frame depends on your class,
form and weapon.

Blood Lords and Thorned Hulks can speed up after landing a Frenzy
attack. Each successful Frenzy hit refreshes the timer. If you have
room, back away and wait for them to slow down before closing in.

Claw Vipers and the Reanimated Horde can rush straight at you. Step
sideways as they approach to dodge the strike. A hit can push you
back, so leave yourself room to move.

Scarab Demons release charged bolts when you hit them. Lightning
resistance helps against a pack. Their Jab can hit twice, so stepping
out of reach after the first swing can save you from the second.

For Double Swing and Frenzy, equip a weapon in each hand. Double Throw
needs two throwing weapons and Dragon Claw needs two claws. If an attack
misses a nearby enemy, move closer and clear any obstacles between you.

Zeal and Fury can continue against nearby enemies when your first target
dies. Fend attacks each enemy once. You only spend mana once per sequence.
Switching weapons or moving to a different area ends the attack.

Outside town, cast Decoy on clear ground near enemies. She stays
where you place her and can draw attacks until she dies or fades.
A new Decoy replaces the old one once the cast succeeds.

Bone Wall grows across the direction you aim. Bone Prison surrounds
an enemy. Both can block your own path, too. Terrain can leave gaps,
and enemies can break individual sections. Remaining sections disappear
after 24 seconds.

Each Skeletal Mage keeps the same element while it’s alive. It fires
poison, cold, fire or lightning bolts. Skeleton Mastery improves the
mages’ bolts and helps both kinds of skeletons defend themselves.

Your Valkyrie gets her own equipment when you summon her. Higher skill
levels unlock better gear, including spear upgrades at levels 8 and 17.
She benefits from points you spend in Decoy, Dodge, Avoid, Evade and
Critical Strike. Summoning her leaves your inventory alone.

A Necromancer can have one golem at a time. Clay Golem slows enemies
in melee. Blood Golem shares stolen life with you and gets some of
your potion healing. Fire Golem burns nearby enemies and can heal
from fire damage.

**Iron Golem consumes the metal weapon or armor you target.** Drop an
item you’re willing to lose, stand nearby and cast directly on it.
A successful cast gives the golem bonuses from the item. A surviving
Iron Golem returns when you rejoin with that character. If you or the
golem die, or if you dismiss or replace it, the item is gone.

At skill level five or higher, a Druid can have five Spirit Wolves,
three Dire Wolves and one Grizzly together. Summoning beyond a limit
replaces the oldest companion of that kind. Spirit Wolves deal cold
damage. Dire Wolves can eat corpses to boost their damage for 20 seconds,
so a vine may have fewer corpses to use. A Grizzly can stun and knock
back ordinary enemies.

A Druid can keep one vine and one spirit at the same time. Summoning
another vine replaces your current vine. The same rule applies to
spirits. An Assassin can have either Shadow Warrior or Shadow Master.

Shadow Warrior follows your selected attacks. Try Fists of Fire,
Claws of Thunder or Blades of Ice up close, then switch to Dragon Claw
to release charges. Blade Fury works at range, and Dragon Flight can
close the gap. Shadow Master chooses among these attacks on her own.

Each shadow has her own charges and temporary gear. She can wear the
same type of helmet and armor as you, with her own bonuses. Your items
stay equipped. Shadow Master gains access to better gear as you raise
the skill. Summon her again to use the new level.

Poison Creeper slows an enemy and leaves poisonous trails. Carrion
Vine uses corpses to restore your life. Solar Creeper uses them to
restore your mana. Both need a moment to feed. If you’re already full
or another skill consumes the corpse first, you won’t gain anything.

Stay near your party’s spirits for their bonuses. Oak Sage raises
maximum life, Heart of Wolverine improves attack rating and damage,
and Spirit of Barbs returns damage to attackers. The bonus ends
when the spirit dies or you leave its range.

An Assassin can have five traps active at once, including Blade
Sentinel. Placing a sixth replaces your oldest trap, even if it’s
a different kind. Each player has their own limit.

Sentries fire a limited number of times. Place them where they
can see enemies. Death Sentry explodes a nearby corpse when enemies
are close enough to take damage. Otherwise it fires lightning.
Blade Sentinel travels back and forth along the path you choose
until it expires.

As an Assassin, you can build up to three charges of each martial arts
skill that grants them. Land a normal attack or a Dragon finishing move
before the charges expire. Each successful hit spends one charge from
each skill you’ve built up.

With two Phoenix Strike charges, your finishing hit releases lightning.
Like the Sorceress’s Chain Lightning, it jumps from enemy to enemy.
A wall or a gap in the pack can stop the chain.

When a nearby party member uses Teleport, you should see them at
their landing spot right away. If an enemy tries to knock you into
a wall or through a tight corner, you should stay in place and keep
walking toward any item you were picking up.

If Bash lands but the enemy stays put, check for a wall or another
enemy behind it. Some enemies resist knockback entirely. Knockback
from equipment works more often against small enemies than large ones.
Equipping a second item with Knockback won’t improve the odds.

Stand close to a fallen enemy with a clear path to it. Find Item and
Find Potion share one search per body, even if you find nothing.
Each point you spend in Find Potion adds one percentage point to your
Find Item chance. Extra Find Potion levels from gear don’t count.

Find Potion can give you stronger healing and mana potions as you advance
through the acts and into Nightmare and Hell.

Life and mana steal depend on physical damage. Berserk converts that damage
to magic, so it won’t refill your life or mana. Some monsters give nothing
back from ordinary life steal. Life Tap can still heal you when you deal
physical damage to them. **Sacrifice costs life when you hit**, so watch
your health closely, especially on Hardcore.

If a spell stops working, check your mana and wait for the casting delay to
end. Mana recovers over time. Healing wells take about 30 seconds to refill.

If a skill disappears after you switch weapons, check which item granted
it. For example, Enigma lets any class use Teleport while wearing the
armor. A bonus to all skills or a skill tree can boost a skill you have,
but it won’t unlock a new one by itself. You still need to spend points
in the required skills to learn the next one.

Keep charms in your backpack to get their bonuses. Check the required
level if a bonus seems to be missing. A charm stops working while you
hold it on the cursor or store it in the Horadric Cube or personal stash.
If you can’t pick up a unique charm, check those places for another copy.

**Chance to Cast** skills fire automatically and cost no mana. Check the
wording on the item. “On Attack” can trigger on a melee swing that misses.
“On Striking” needs a hit that gets past the enemy’s block. When you
wield two weapons, use the weapon that grants the effect.

If you take more hits while running through a pack, switch to
walking before you get close. On a running step, defense won’t
make a melee attack or an arrow miss you. Your shield’s chance
to block drops to a third of its usual value, up to 25%.
You can still move out of an attack’s path.

If your defense drops after a fight, check your armor and shield.
At zero durability, a piece stops providing defense and bonuses.
A broken shield also stops blocking. Visit a smith to repair it.
You can still use the potions in a broken belt while you wear it.

Blessed Hammer sends one hammer spiraling out from where you cast it.
Moving your Paladin won’t move the center of the spiral. Try casting in
open ground because walls stop the hammer. It can strike several enemies
but only hits each one once per cast. Concentration increases its damage,
and magic immunity still protects enemies.

If Smite or Holy Shield won’t work, check that your Paladin has an
unbroken shield equipped on the weapon set you’re using. Smite uses
the shield’s damage. Holy Shield improves your defense and chance
to block, and adds damage to Smite while it’s active.

If melee attacks suddenly feel weak, check the weapon in each hand.
A broken weapon stays in its slot and loses its damage and bonuses.
Two-weapon attacks need both weapons in working order. Switch to a
spare or visit a smith. Impale can wear down a spear or use up a
whole javelin from a stack.

A smith can’t repair ethereal gear. If it has a self-repair bonus,
give it time to recover before it breaks. Self-repair stops at zero
durability.

For a skill with limited charges, wear the item, equip it in your active
weapon set or keep the charm in your backpack. Select the skill again after you
rejoin. Each cast spends a charge instead of mana. A smith can refill
skill charges even when the item has full durability. **Repair All**
includes the cost of those refills.

Two items of the same type can sell for different amounts. For example,
a ring that reduces damage by two can fetch more than one that reduces
it by one. A merchant’s payout limit can hide that difference. For items
with charges, the skill level affects the price and the number of missing
charges affects the refill cost.

Stay near the merchant while shopping, repairing gear or hiring a
mercenary. If you walked away and a purchase failed, speak to the
merchant again. **Repair All** covers equipped gear. Select a damaged
item in your backpack to repair it separately. Smiths can’t repair
ethereal gear. In Act IV, visit Halbu for repairs.

Shops carry different supplies. In Act I, Charsi and Gheed sell arrows
and bolts. Visit Akara for potions, scrolls, tomes and keys. Buying a key
adds it to a stack in your backpack if there’s room. If you’re holding
the stack, put it down first.

Quiver prices depend on how many arrows or bolts are left. Tome prices
include the scrolls inside. Merchants also factor in armor defense and
socketed items. If **Repair All** fails, check whether you can afford
to refill your throwing weapons as well as repair your gear. You can
select a single item for repair instead.

When you gamble, you’ll see 14 unidentified items, including a ring and
an amulet. Equipment prices rise as you level up. Rings and amulets keep
their base prices. Buying an item reveals its properties and gives you
another chance to buy the same type.

Telekinesis can pick up gold, loose scrolls and potions from a distance.
Walk over to weapons and armor to pick them up. You can also use
Telekinesis on nearby chests, doors, shrines and waypoints. Keep a
clear line of sight. When used against an enemy, the spell deals
lightning damage and can knock the enemy back.

When you buy or repair items, the merchant uses the gold you carry first,
then draws any shortfall from your personal stash. The same applies to
gambling and mercenary fees. Gold in shared tabs is unavailable. You can
carry 10,000 gold per character level and store 2,500,000 in your personal
stash. Stand close to the stash when moving gold.

To travel east with Warriv, defeat Andariel first. To sail with Meshif,
defeat Duriel. In Expansion, Tyrael can take you to Act V after you defeat
Diablo. Stand near the character and put down anything you are holding in
your inventory before choosing the travel option.

After defeating Blood Raven, talk to Kashya for a free Rogue if you have
no mercenary. If your mercenary died, you can still revive them. You can
also hire a Rogue for gold starting at level 9 or after defeating Blood Raven.

In Act III, look for a Jade Figurine after defeating a Champion or
Unique monster. Only one drops per game. Leave two spaces in a vertical
line in your bag. Take the Jade Figurine to Meshif in Kurast Docks
and give the Golden Bird to Alkor. Keep the item in your bag until
you hand it over.

Party members should meet in Kurast Docks before handing in the bird.
Talk to Alkor again to collect your Potion of Life. Drink it on the
difficulty where you earned it to gain 20 maximum life permanently.
If you lose the figurine or the bird, start a new game to look for
another figurine. If you lose the unused potion, ask Alkor for it again.

In the Ruined Temple, open the bookstand and pick up Lam Esen’s Tome.
It needs a two-by-two space. Bring it to Alkor for five attribute points.

In the Flayer Jungle, select the blade on the altar and defeat the Rat
Man who appears. Pick up the Gidbinn and bring it to Ormus. Talk to
Asheara, then return to Ormus for a ring. Asheara gives you an Iron
Wolf if you have no mercenary. She won’t replace a fallen mercenary.

Keep the quest item in your bag when you hand it in. Party members
should meet in Kurast Docks before the hand-in. If the item was left
behind in another game, you can look for it again in a new game.

In the Frigid Highlands, break the prison door at each of the three
pens. Keep fighting until all five prisoners in each pen have reached
their portal. You can’t use it yourself. If anyone dies along the way,
start a new game and rescue all fifteen again. Stay close to your party
at the last door. Return to Qual-Kehk for Ral, Ort and Tal. Check the ground
if your bag is full. You can now hire a Barbarian from him.

Find Anya in the Frozen River near Frozenstein. Select her in the ice,
then return to Malah in Harrogath for a potion. Keep it in your backpack
and select Anya again to free her. Stay nearby if a party member is
doing the rescue. Return to Malah for the Scroll of Resistance. Use it
to gain 10 points each of fire, cold, lightning and poison resistance.

If your bag is full, check the ground at your feet for the potion or
scroll. Check your stash and Horadric Cube before asking Malah for a
replacement. Use each item on the difficulty where you received it.

After defeating Radament, use the Book of Skill in your bag to gain one
skill point. If your bag was full, clear a two-by-two space and talk to
Atma for the book. Each bonus works once per difficulty. Older characters
who already received these bonuses automatically keep them.

After rescuing Anya, talk to her in Harrogath for a rare item for your
class. If your bag is full, check the ground at your feet. This reward
is separate from adding your name to an item.

At the Arreat Summit, use the altar to challenge the Ancients. Opening
a Town Portal during the fight resets it. Stay close to your party and
survive the last kill to earn credit. You need level 20 on Normal, 40
on Nightmare or 60 on Hell. If the way to Worldstone Keep stays closed,
check your level and try the altar in a new game.

At level 8 or higher, look for the Horadric Malus on its stand near
the Smith in the Barracks. You don’t have to defeat him first. Select
the stand, then pick up the hammer. It needs one space across and two
down in your bag. Bring it to Charsi to unlock an imbue. You can save
the imbue for later. If the stand is empty and you lost the hammer,
check your stash and Horadric Cube before trying a new game.

For Charsi, Larzuk or Anya’s item reward, stand nearby with the weapon or
armor in your backpack. If you’re holding an item that has no spot in your
backpack, make room for the whole item before claiming the reward.
Each reward works once per difficulty.
Charsi can turn a nonmagical item without sockets into a rare item starting
at character level 8. Imbuing a staff, wand or other eligible gear
rerolls its individual skill bonuses. You can lose a favorite skill this
way. Check the new bonuses and required level before equipping it.

Larzuk needs an item that can have sockets and has
none yet. Anya can add your character's name to an item after you defeat
Nihlathak. If the menu stays open, check the item in your bag before
trying again.

If you leave with no mana or stamina, rejoining won’t refill it.
Give your character time to recover before casting a spell or running.

New **Classic** and **Expansion** heroes start with a class weapon,
four healing potions, a Scroll of Identify and a Scroll of Town Portal.
This also applies to Hardcore and Ladder heroes. The Sorceress gets
a staff with Fire Bolt and the Necromancer gets a wand with Raise
Skeleton. The other five original classes also get a buckler.

Older Classic heroes may have a Tome of Town Portal instead of the
new gear. You can keep playing them. Rejoining a game, converting a
Classic hero to Expansion or finishing a Ladder season won’t refill
your inventory.

If the game closed when you filled your belt or loaded a character with
potions, try joining a fresh private game with that character. You do not
need to delete the character or start over. If a potion seems to be missing,
check your belt as well as your backpack after you rejoin.

If you change areas or return to town after dying while holding an item
from your bag, Cube or stash, look in its original space. You can select
a different item and drop it
with **Y**. If you couldn’t enter the new area, the first item stays
selected. Put it back before trying to drop something else.

Put down anything you’re holding before sorting your bag or refilling
your belt. If an item moved while you were sorting, try again. To sort
your personal stash, stand beside it.

Shared stash tabs are experimental and off by default. An operator can enable
them temporarily for a test character. Access is checked when you join a
game. Move items and gold back before the trial ends. Keep valuables in
your personal stash. Seeing the Shared tab does not mean you have access.
Test with a spare item and check where it lands after you rejoin.
Check the prompt before holding **Y**. It should say **Move to Shared**.
If it says **Move to Private**, the item will go to your personal stash.
If you moved gear from Shared to the same spot in your personal stash,
select it again there before equipping, swapping or dropping it. A delayed
button press from the old tab should leave it in place.
For manual transfers, stand beside the stash, pick up a spare item with
**A**, select an empty space on the destination page and press **A** again.
If you disconnect while holding an item, check its original space after
rejoining. Finish placing it before switching characters.
If an extra icon follows your cursor or the **Place** prompt is missing,
leave and rejoin before trying again. Check the original shared page first.
You can also hold **Y** to move an item directly to your backpack.

If you pick up a scroll or potion and place it over an occupied belt
slot, check your cursor for the item you replaced. Choose where to put
it before closing the menu. If you disconnect during a swap from Shared,
check your backpack first. If it was full, check the original shared tab.

When testing a quick move between your belt and a shared tab, stand
beside the stash and leave an empty space for the potion. Check the
belt and the selected tab after you rejoin. You can take potions from
last season’s tabs, but you can’t put them back there.

When testing **Equip** from Shared, stay beside the stash and leave
room in your backpack for the gear you’re replacing. If the item
stays on your cursor, place it in your backpack and equip it there.

If a two-handed weapon replaces both items in your hands, leave room
for both on the current shared tab when using quick equip. If you pick
up the weapon first or take it from last season’s stash, leave room for
both items in your backpack instead.

Check the prompt on equipped gear. Hold **A** for **Unequip** to move
it to your backpack. When **Move to Shared Stash** is shown, hold **Y**
to send it to the selected shared tab.

If holding **Y** leaves arrows equipped, tap **A** to return them to
your backpack. Select the arrows there and hold **Y** to move them to
Shared. When reporting a failed move, include the tab and button you used.

Before switching to a smaller belt, leave one backpack space for each
potion in the rows you’ll lose. If the old belt goes into your backpack,
it needs two spaces side by side. If there isn’t room, the belt stays on.

If you’re moving an equipped belt to Shared, leave room for the belt
on the selected tab and space in your backpack for the extra potions.
If the move fails, take the belt off first and move it from your bag.

If you’re testing a swap with a potion you picked up from Shared, check
the original space for the potion that was on your belt. For a potion
from last season, pick an empty belt slot instead.

If you’re testing shared tabs, use one expansion
character at a time and leave the game before switching characters.
Hardcore characters and current Ladder characters have separate tabs.

Check the button prompt before moving an item out of Shared. Tap **Y**
to drop it on the ground or hold **Y** to move it to your backpack.
Dropped items stay in that game. Pick them up before you leave.

If you disconnect while dropping an item or gold, rejoin with the same
character and check your inventory and belt before trying again. Other
players can pick up the drop once it appears on the ground.

If enemies freeze when someone drops loot, include the area, the item
or gold amount and the approximate time in your report. Mention whether
other players saw the pause too.

If the server restarts during a drop, it can restore an item or gold
that hadn’t yet been released for pickup. Check the original stash tab
if you dropped the item from there. Once the drop is available to other
players, it stays in that game and can disappear when the game ends.

If a drop fails to save just after you picked up loot, the server retries
the save with the loot you had before the drop. Check your gold balance
too. A second item you were walking toward may still be on the ground.

If you can’t rejoin right after picking up loot and leaving a game,
wait a minute and try again. A delayed save can temporarily keep your
character and shared tabs busy. If this continues, report the character
name and the time you left the game. After a restart, the server can retry
a delayed save if it still has a recovery copy. If any items are missing,
include their names in your report.

When all your storage is full, an item in your personal stash may
briefly disappear as you put down a shared item. Check that it returns
to the same space. If the dropped item still follows your cursor, close
the stash and look for its name on the ground near your feet. Make room
and pick it up before leaving the game.

When you pick up gold, you split it with party members in the same area.
You keep any coins left over after the split. For example, if three of
you share 101 gold, you get 35 and the others get 33 each. This also
applies to gold a player drops. Check the ground for any gold you
couldn’t carry.

If you’re testing gold transfers, stand beside the stash and check both
balances before trying again. Each shared tab holds up to 2,500,000 gold.
Shops use the gold you carry and your personal stash.

When testing after a Ladder season ends, use a non-Ladder character of
the same type. If the **Past** tabs appear, take out any items and gold
you want to keep before the next season starts. You can’t put anything
back into those tabs. If your previous game is still closing, wait for
it to finish and rejoin. The Past tab display is still being tested.

When equipping a two-handed weapon, leave room for both items you’re
taking off. If either won’t fit, your gear stays in place. Use arrows
with a bow and bolts with a crossbow.

You have four belt slots without an equipped belt. A larger belt unlocks more
rows. To drop a potion from your belt, highlight it and press **Y** when
you see **Drop**. The remaining potions in that column slide down to fill
empty slots. You can also move a potion to your bag, the Horadric Cube or
your personal stash. If the destination changed, select an empty space and
try again. Stay near your stash to move items into it.

When you pick up a healing, mana or rejuvenation potion, check your
belt first. It can go above a matching potion or into an empty bottom
slot, even with a full backpack. A scroll fills a matching tome first.
It can also go above a matching scroll on your belt. Look for loose
scrolls in the bottom-right corner of your backpack.

Before you remove a belt or switch to a smaller one, leave room in your
bag for potions in the extra rows. If they won’t fit, your belt stays on.
After you die, you can still use the bottom row in town. Potions in
the extra rows stay with your belt. Recover your gear to see them
in their original slots again.

In Act II, leave a two-by-two space in your bag before opening the Horadric
Cube chest in the Halls of the Dead. If your bag was full, make room and open
the chest again. The Cube has a three-by-four storage grid. Empty it before
dropping it.

You can leave the Cube in your personal stash and use it while standing
beside the stash. To use it away from town, move the Cube into your bag
before you leave.

To use the Cube, put only the ingredients for one recipe inside and choose
**Transmute**. Try three small rejuvenation potions to make a full rejuvenation
potion. You can also combine gems, upgrade runes, assemble the Horadric Staff
and Khalim's Will, and use some repair and socket recipes. Some rune upgrades
require a Ladder character. If nothing changes, check the ingredients and remove
extra items. You can craft gear and upgrade eligible rare and unique equipment.
Check the new level requirement before you swap gear.

If a quest object does nothing, check which item you're carrying.

- **Tal Rasha's Tomb** — Take the finished Horadric Staff out of the Cube
  and put it in your backpack before using the holder in the correct tomb.
- **Travincal** — Equip Khalim's Will on your active weapon set and strike
  the Compelling Orb. If you defeated the Council with a full backpack,
  make room and use the Orb to recover the missing flail.
- **Hellforge** — Use the forge once to place Mephisto's Soulstone, then
  equip the Hellforge Hammer and strike the forge. If you already defeated
  Mephisto or Hephasto on an older save, make room in your backpack and
  use the forge to recover missing items. Check your stash and Cube first.

Choose the order of your runes carefully. A rune word needs the right base
item, the exact number of sockets and the runes in the right order. To clear
all sockets, combine the item with a Hel rune and a Scroll of Town Portal in
the Cube. **This destroys every rune, gem and jewel inside the item.**

A tome holds up to 20 matching scrolls. Using the last charge leaves the empty
tome in your inventory. You can refill it by picking up matching scrolls.

You can use keys, scrolls and socket fillers directly from your personal
stash or the Cube. To refill a stored tome, move a matching scroll onto
it. Picking up or buying a scroll automatically refills only a tome in
your backpack.

Exploding barrels can hurt you, your companions and nearby monsters.
One blast can set off other exploding barrels. Ordinary barrels can hide
loot or a monster, so leave yourself room to move.

Once you break a barrel, you can walk through the space it occupied.
If a monster comes out, you may need to clear it first.

To open a locked chest, keep a key in your backpack. Keys in the Cube,
in your stash or held on the cursor won’t work. Opening the chest uses
one key for the whole party. Assassins can open it without a key.

Move a stack of keys onto another stack to combine them. Each stack holds
up to 12 keys. Any extras stay in the original stack. You can also move an
item directly onto the Horadric Cube if there is enough room inside.

To open the Secret Cow Level, finish the last act on your current difficulty.
Collect Wirt's Leg in Tristram and combine it with a Tome of Town Portal in
the Rogue Encampment.

For the Pandemonium Event, play an expansion character on Hell difficulty.
Hunt the Countess, the Summoner and Nihlathak for keys. In Harrogath, combine
one of each key to open a portal. Open all three in the same game to reach
three different bosses. Combine their organs in Harrogath to open the final
portal. The last of the three bosses there drops one Hellfire Torch for the
group.

Keep some space in your bag when turning in quests. If a reward won't fit,
look on the ground beside your character before leaving the game.

Normal, Nightmare and Hell track quests and waypoints separately. Older saves
keep their previous shared unlocks in Normal. You may need to find waypoints
again in Nightmare or Hell.

Meteor lands where you aimed, even if the enemy moves. The fire
continues to burn after impact. Blizzard hits where individual ice
shards land, so an enemy inside the storm can escape damage. Frozen
Orb bursts early if it strikes a wall.

Nova, Frost Nova, Poison Nova and Howl spread outward from your
character. Distant enemies react later than nearby ones. Walls can
block the wave. Fire Ball and Glacial Spike hit nearby enemies when
they land, while Bone Spear can pass through several enemies.

Confuse and Attract can make monsters fight each other. If another
player’s mercenary kills a monster you cursed with Attract, the kill
counts for that player and their eligible party members.

Taunt draws an enemy toward you, while Terror makes it run away.
Conversion and Mind Blast can temporarily turn a monster into an ally. It
stays behind when you change areas. Once the effect ends, it can
attack you again.

Blinded enemies can stand still until someone comes close enough to
hit. This can happen after Dim Vision, a Raven attack or Cloak of
Shadows. If enemies stay frozen after the effect wears off, include
your skills and the area name in your report.

Fade and Burst of Speed replace each other. Fade shortens new curses.

Succubi close in for melee attacks. Stygian Furies can keep firing
magic bolts from a distance. If your maximum mana is at least as high
as your maximum life, either enemy can curse you with Blood Mana.
Casting spells then costs life, even when you teleport. Stop casting
until it wears off or visit a healer in town. Characters with more
maximum life than mana can lose defense instead.

Poison from an emerald in your weapon takes time to deal its full
damage. Switching weapons after firing keeps the bonuses on the
arrow you already fired. Poison Dagger requires a dagger or throwing
knife. The stab can miss or be blocked.

If poison leaves you at 1 life, another hit can still kill you. Drink
an Antidote Potion to clear the poison. A Thawing Potion clears chill
and freeze. Both give 30 seconds of resistance to the matching damage
type. Drinking another of the same kind extends the time. A Stamina
Potion refills stamina and keeps it full for 30 seconds.

Energy Shield spends mana to protect your life. The shield takes
its share of a hit before your resistances reduce the remaining damage.
Poison gets through. Spending skill points on Telekinesis reduces
the mana cost of absorbing damage. If your mana runs out, refill it
and cast Energy Shield again.

Wraiths and Willowisps can drain mana and heal themselves when they
hit you. Swarms and mosquitoes can drain stamina.

Outside town, holding the stick to run drains stamina with each step.
The Assassin uses less stamina than other classes. Walk to recover
stamina or stand still to recover it faster. If the bar empties, stop
moving until it starts to fill. A Stamina Potion or an active Stamina
Shrine protects you from stamina drain.

Only one timed shrine bonus can be active at a time. Using a second
timed shrine replaces the first bonus. A monster curse can also
remove it. A Skill Shrine boosts skills you already have.

Your mercenary and mobile summons follow you between areas. Companions now walk
at different speeds. A chilled companion may lag behind, and a nearby
enemy can draw it into a fight. Melee companions move closer to small
enemies before swinging. If you get far enough ahead, your companions
can reappear near you.

Place fresh traps in the new area. If a companion goes missing, tell us
which areas you traveled between and whether you used a portal.

After a disconnect, the character screen can open on **New Character**
even when your online heroes are available. Press **Down** to highlight
**Online**, then press **A**. If the list is still empty, switch to
**Offline** and back to **Online**. If needed, close the game completely
and start it again. Check the list before creating a new character.

Psychic Hammer deals physical and magic damage to one enemy. Aim at the
enemy or near its feet. If there’s a wall between you, move into view and
try again. A wall behind the enemy can block the push without blocking
the damage.

A defeated monster can stay on the ground until its body decays or a skill
uses it. If a monster looks frozen but can still hurt you, include that
detail in your report.

Zombies walk slowly and can pause between swings. If one appears to
jump forward, note whether it happened as you stopped moving or just
before it attacked. Keep the enemy and your life orb in view if you
record a clip. For hits from a distance, check for nearby archers or
quill rats too.

If the entire game is silent in Harbor on desktop, close the game and
check **Audio** in Harbor’s settings. If **Output Engine** is set to
**Null**, choose **SDL3** if available and start the game again.
Null turns off all game audio, including menu sounds.

If only some sounds are missing, open **Options** and select **Audio**.
Check **Sound** and **Sound Effects**, then scroll down to the individual
sliders. Even with both main sliders at 100, a category set to zero stays
silent. Check **Monsters** for enemies, **Combat** for hits, **Skills** for
spells and **Items** for drops. Apply your changes before testing again.

To check item sounds, stand somewhere quiet in town. With **Items** turned
up, drop a Scroll of Identify with **Y**, close the inventory and pick it
up with **A**. Listen for a short sound as you pick it up. It can be much
briefer than the drop sound. If either is silent, tell us which action
you tried and whether you hear the scroll move inside your bag.

An item already on the ground shouldn’t play its drop sound each time
you walk past.

If you can see a friend’s target taking damage but can’t see or hear
the attack, stand together and try again. Compare a single button press
with holding the button down. Tell us which weapon or spell your friend
used, whether they aimed at an enemy or the ground, and what each of
you saw and heard. Mention if either of you had just entered the area.

If a Fallen Shaman seems to hit you from far away, watch for a fireball.
Shamans can also raise fallen enemies. If you take damage without seeing
the shaman move, a short clip with both the shaman and your life orb
in view will help us check what happened. Mention whether you heard
the spell or only the impact.

If enemies stand still, jump across the screen or stop making sounds, note the
area, difficulty and time of the encounter, including your time zone. Tell support
whether you were alone in an online game or playing with friends. For sudden
jumps, include which graphics mode you used, whether you were moving or
standing still, and whether one enemy moved or the whole group did. If enemies
look frozen, tell us whether they still approach, swing or make a sound. If your
life stays at 1 and you cannot move, include whether the death screen
appeared and whether you could return to town. For a regular character,
note whether you returned on your own or the game sent you back after
about ten seconds. Your life orb can refill before the town appears.
Wait for the town name on the map before moving. If you stay where you
died, tell us which area the map shows, how long you waited, and whether
taking a step put you back in combat.

If your bow won’t fire, equip arrows. Crossbows need bolts instead.
Magic Arrow works with an empty quiver. Multiple Shot and Strafe use
one arrow or bolt for the whole volley. If shots keep missing, step
clear of walls and doorways. Enemies can move out of the way while
a shot is in flight. You can also miss an attack even when the
arrow reaches its target. If shots repeatedly miss a stationary enemy
in open ground, try firing from a different angle. Include the skill,
distance and direction in your report.

If you can’t throw a weapon, check its remaining quantity. Double
Throw needs a throwing weapon in each hand with at least one left
in each stack. A blacksmith can refill a non-ethereal stack. If the
weapon replenishes itself, leave it equipped while you play. It can
recover even when the count reaches zero.

Some traps can attack without moving. Step behind a wall to break
their line of sight. In Nightmare and Hell, some quill rats can hurt
you when you hit them up close. Attacking from a distance avoids
that reflected damage.

If your mercenary won’t take an item, check that they’re alive and
can wear it. Quick transfers need room in your backpack for the old
gear. If your backpack is full, take the item off manually to hold it.
When hiring a replacement, you’ll need space for all of your
current mercenary’s gear. Reviving them keeps their gear equipped.

Check the mercenary’s skills and price before hiring. Rogues can fire
elemental arrows, Desert Guards share an aura, Iron Wolves cast spells
and Barbarians can stun enemies. Stay near your Desert Guard to benefit
from their aura. Nearby party members, their mercenaries and their
summons can benefit too. Your mercenary keeps their specialty when you change
difficulty or revive them.

Increased Attack Speed helps mercenaries fire arrows or swing their
weapons more often. Faster Cast Rate helps Iron Wolves cast more often.
A lightning Iron Wolf fires a fan of Charged Bolts. A Desert Guard’s Jab
can hit twice, but the enemy can move out of reach between hits.

If your mercenary stops gaining experience, check their level. They
can catch up to yours, then they’ll need you to level up first. Keep
them alive and fight together. Kills by other party members don’t count.

Your mercenary earns more experience for landing the finishing blow
than for helping with one of your kills. This includes enemies killed
by a Desert Guard’s Holy Freeze or by damage your mercenary reflects.
On those kills, the game adds your mercenary’s Magic Find and Gold Find
to yours.

If your mercenary poisons an enemy or makes it bleed, the damage can
continue after the mercenary dies or you hire a replacement. Stay in
the area to receive credit for the kill. Leaving the game ends those
effects. Another player’s poison can still damage the same enemy.

If your weapon set won’t switch, put down anything you’re holding and
recover your gear if you’ve died. Check that you can use the second set
without bonuses from the first. Each set remembers its selected skills.
If you equip a two-handed weapon by hand, leave room for the item in
your other hand. You’ll be holding the item you replaced, even if it
won’t fit in your backpack. Place it before closing your inventory.
Quick transfers need room for both items.

If a set bonus is missing, count the different pieces you’re wearing.
Two copies of the same ring count as one piece. Your mercenary’s gear
and weapons in your inactive set don’t count toward your total. Some
bonuses need a specific pairing. Civerb’s Ward gains mana with the
Icon and poison resistance with the Cudgel.

If an item won’t equip, check its class, slot, level, Strength and Dexterity
requirements. Bonuses from the item you’re replacing and weapons in your
inactive set don’t count toward the new item’s requirements.

You can equip gear and put potions on your belt from the Cube or your
personal stash. Stay near the stash while using it, including when you’ve
stored your Cube there. When you take off gear, check the selected
destination for enough space. If you’ve moved the item since selecting
it, select it again in its new slot.

If you disconnect while
holding an item from your bag, Cube or personal stash, look in its original
slot after you rejoin.

Check the name on your scroll or tome before using it. Identify reveals
an item’s properties. Town Portal opens a way back to town.

To drop an item, open your inventory, highlight the item and press **Y**
when the **Drop** prompt appears. Empty the Horadric Cube before dropping
it. Look for the item on the ground near your feet. Press **A** to pick it
back up before leaving if you want to keep it.
If another player picks up an item while you’re walking toward it and
drops it again, press **A** at its new location to pick it up.

For a missing item or a change in gold, experience or skill points, include what
you saw before and after **Save and Exit**. Mention whether you used a waypoint,
a shop or your stash. Keep valuable items in your stash while testing. Other
players can pick up items you drop.

Online play is still being tested on Switch. Quest progress, shops and character
recovery may differ from offline play. Avoid using a Hardcore character to test
combat or recovery.

## Switch NAT Type F

If you can sign in but cannot join a race or room, check
[service status](https://status.openpak.org) first. A failed NAT test alone cannot tell
you whether the cause is your Switch, router, provider or a service outage.

1. Open **OpenPak Switch Patcher** on your emuMMC. If **X Network Diagnostics** is
   missing, update the patcher from the OpenPak eShop. On older builds (v0.3.41 or
   later), select **OpenPak** again and reboot to refresh the hosts files.
2. With OpenPak active, press **X** from the network list. If the hosts files need
   attention, back up any custom edits first. Press **A** for **Repair network
   configuration**, then **A** to confirm or **B** to cancel. Repair replaces managed
   hosts files and sets competing files aside. An existing `.bak` keeps the original
   copy, so edits made since that backup can be lost. Leave the backups in place.
3. **Reboot** after repair, even if you chose Later. The reminder only tracks changes
   made while the patcher is open. Return to diagnostics and press **X** to retest.

| Result | Next step |
| --- | --- |
| System clock is out of sync | Select **Sync clock** right inside Network Diagnostics (or on Switch Patcher's main screen) to fix your console's clock, then retest. If automatic sync isn't available, open **System Settings → System → Date and Time** and enable **Synchronize Clock via Internet**. An out-of-sync clock commonly causes sign-in, eShop, and game connection errors. |
| DNS fails, returns a blocked address or gives the same address twice | Check for another network tool or DNS filter. Keep OpenPak's protections in place. The UDP checks use OpenPak addresses directly, so they can pass even when DNS fails. |
| Network profile or sign-in configuration unavailable | Check your internet connection and service status. A successful response only confirms the public endpoint answered. Verify your Switch under **Linked platforms** on [your account](https://openpak.org/account). |
| One or more UDP replies missing | Compare the test on another trusted network. If it only fails at home, ask your network administrator about outbound UDP 10025 and 10125 and return traffic. |
| External mapping varies by destination | Your network may restrict direct connections. Compare another network and ask your provider about NAT or CGNAT. This result cannot identify CGNAT by itself. |
| All checks pass but the game still fails | Check both players' game updates and try another peer. These checks cannot assign a NAT grade or guarantee a match. |

Press **Y** on the results screen to replace `/switch/openpak/diagnostics.txt` on the SD
card. It contains the patcher version and check results. It excludes addresses, account
details and packet contents. Nothing is uploaded automatically. Share just that file,
the error code, game version and whether another network helped.

### Automatic backup connections on Switch

Games still try to connect players directly first. If two players need a
backup connection, both games must ask for it before OpenPak can match
them that way. There’s nothing to turn on. A game may use this option in
some modes and skip it in others.

OpenPak is testing this option for the following games. A listing here
doesn’t guarantee that you can join or finish a match on NAT Type F.

- Animal Crossing: New Horizons
- ARMS
- Clubhouse Games: 51 Worldwide Classics
- Don’t Starve Together
- Duck Game
- Full Metal Furies
- Gang Beasts
- Heroes of Hammerwatch
- Kirby’s Dream Buffet
- Lethal League Blaze
- Luigi’s Mansion 3
- Mario Golf: Super Rush
- Mario Kart 8 Deluxe
- Mario Party Superstars
- Mario Strikers: Battle League
- Mario Tennis Aces
- Monopoly for Nintendo Switch
- Risk of Rain 2
- SpeedRunners
- Splatoon 2
- Streets of Rage 4
- Super Mario 3D World + Bowser’s Fury
- Super Mario Maker 2

If you report a disconnect, include the game, mode, version, error code,
time and time zone. Tell us whether it happened while joining or during
play. For Super Smash Bros. Ultimate, specify Quickplay or Battle Arena.
Automatic backup connections haven’t been confirmed for that game.

### Among Us signs in but cannot open a room

On Harbor, check that the Among Us update matches the OpenPak Switch
Patcher files installed for that game. The tested version is **2026.18.0**
(build **7239**). Restart the game after updating. Complete the first-run
prompts, then use **Play** to create a private game on **The Skeld**.
Seeing your character in the lobby with **1/10** players confirms that
you reached the game server. **Find Game** can be empty if no one is
hosting a public room in your region.

If the screen stays black when you create another room, close Among Us
and relaunch it. In the December 16, 2026 Harbor test, sign-in persisted
and private hosting worked again after a restart. Joining from another
account and completing a match still need verification. **Beans and Stars do not display OpenPak Rewards
points.** Opening the shop does not transfer your balance.

### Mario Kart 8 Deluxe stops at Friends

If **Friends** opens but **Create Room** returns a communication error, leave Online
Play and reconnect. A server fix lets the game load the full tournament list before
creating a private room. You do not need to delete your save or favorites.
If **Join** is greyed out on the friend card, use the five-character room ID.
The host selects **Create Room**, chooses a kart and presses **+** to show the ID.
The other player opens **Friends** or **Friends and Rivals**, chooses **Search by
Room ID** and enters the code. Share the ID only with the intended players.
If an older server gives you an ID containing **Z**, recreate the room. The game disables that key.

If the error persists, report the game version, time in UTC and whether the host
saw a room ID. If the code was accepted but only the second player fails to join,
check both players’ NAT types.

### Strict or low NAT in peer-to-peer rooms

In peer-to-peer games without server relay (including *Mario Kart 8 Deluxe* on Switch,
Wii U and 3DS games such as *Mario Kart 8*, *Mario Kart 7* and *Splatoon*, Wii and DS
games such as *Mario Kart Wii*, and PS3 / Xbox peer-to-peer rooms), OpenPak checks
reported NAT compatibility before admitting players to an active room. Players with strict
or symmetric NAT (Switch NAT Type C or D, PS3 NAT Type 3, Xbox Strict NAT) are not seated
into rooms containing incompatible peers (moderate or strict NAT) so the existing room
stays connected instead of disconnecting everyone. Auto-matchmaking places them into an
open-NAT room or starts a separate room, and direct friend or code joins to an
incompatible room are refused. Consoles on the same home LAN can still join each other
directly.

### NAT checks and Switch Patcher v0.4.1+

Starting with **OpenPak Switch Patcher v0.4.1**, OpenPak's boot package (`package3-openpak`)
routes Switch connection and NAT tests directly to OpenPak automatically. Update Switch Patcher
from the OpenPak eShop, reapply **OpenPak** and reboot — even if your Switch Wi-Fi settings
still use 90DNS or a router/Pi-hole blocklist for Nintendo domains, NAT checks no longer fall
through to blocked resolvers.

*(The older [experimental emummc.txt](../assets/switch-nat-trial-1/emummc.txt) test file is
superseded by Switch Patcher v0.4.1+.)*

## Switch error codes

| Code | What it means | What to do |
| --- | --- | --- |
| **2124-3001** | "A software update is required." OpenPak only accepts the latest version of each game. | Update the game to its latest version. OpenPak never forces a download; it only refuses old versions. |
| **2123-0011** | The console could not register a device certificate, so sign-in failed. This happens on a blanked (`blank_prodinfo_emummc=1` / `blank_prodinfo_sysmmc=1` / Incognito) or rebuilt `PRODINFO` when running an older Switch Patcher (before v0.4.0), when booting stock `/atmosphere/package3` instead of `/atmosphere/package3-openpak`, or when an app tries to connect to a host that is not redirected to OpenPak. | Update to **OpenPak Switch Patcher v0.4.1+**, select **OpenPak** again, and reboot through your OpenPak hekate entry (`atmosphere/package3-openpak`). You can keep PRODINFO blanking enabled; v0.4.0+ generates a per-console fallback client certificate automatically. |
| **2122-2404** | Splatoon 2 could not fetch background stage data. | Reconnect to OpenPak and reopen the game. If the error persists or the stage rotation is missing, report the game region, time and time zone. The US, EU, and JP editions share a rotation. |
| **2801-9996** | Upload failed after pressing **Post** in Splatoon 2. Older network rules can send the sharing page to the wrong service. | Connect to the internet, open Switch Patcher, select **OpenPak** again and reboot. If posting still fails, report whether you saw the OpenVerse page and include the time and time zone. |
| **2618-0201** | The game could not connect to another player. | Follow the [Switch NAT checks](#switch-nat-type-f) on both consoles. |
| **2618-0006** | A game's NAT check failed, usually because the console's DNS blocked or misrouted the connection test, or because an older boot package or hosts file failed NAT check lookups. | Update to **OpenPak Switch Patcher v0.4.1+**, reapply **OpenPak** and reboot through `atmosphere/package3-openpak` (which routes Switch connection and NAT tests directly to OpenPak automatically). If it persists, run **X Network Diagnostics** and check [status.openpak.org](https://status.openpak.org). |
| **2124-5110** | The OpenPak account is suspended or has been deleted. | If you think this is a mistake, write to [contact@openpak.org](mailto:contact@openpak.org). |
| **2321-2304** | In Pokémon Scarlet or Violet, the online service could not complete sign-in. | Check that the game is up to date and your OpenPak account is linked. From the main menu, press **L** to retry. If it persists, report the edition, version, time and time zone, and whether the game closed or returned to Offline Mode. |
| **Splatoon 3 Side Order save error** | The game can clear an optional attachment even when no previous stats exist. | Keep your local save. If the error repeats, report the time, time zone and what you were doing in Side Order. |
| **2321-4224 after posting in Splatoon 3** | OpenVerse can save your post before the game uploads its own drawing attachment. | Check OpenVerse before retrying to avoid duplicate posts. If the post is there, report the error time and time zone and whether you saw an upload error. Leave the game open while the drawing uploads so it can be indexed for the plaza. |
| **2321-4224** | Pokémon Scarlet or Violet could not complete a server request after sign-in. | Retry from the main menu. If the error returns, report your edition, game version, time and time zone, and the action that triggered it. |
| **2321-4992** | Newer Switch online games (such as *Splatoon 3*, *Super Mario Party Jamboree*, *Stardew Valley*, *Super Mario Bros. Wonder* or *Pokémon Scarlet and Violet*) could not complete a connection to their game server. On a Switch, this commonly happens—even when sign-in, Friend List, and other games work—when the console did not boot OpenPak's boot package (`atmosphere/package3-openpak`), leaving the OpenPak certificate overlay inactive. | Check [status.openpak.org](https://status.openpak.org) and confirm the game is on its latest version. On a Switch, check that your Hekate emuMMC entry boots `pkg3=atmosphere/package3-openpak` or `fss0=atmosphere/package3-openpak` (not `payload=bootloader/payloads/fusee.bin` or stock `atmosphere/package3`) and that no separate `/bootloader/ini/` entry overrides it; then update OpenPak Switch Patcher, select **OpenPak** again and reboot. On PC or Android, use the latest Harbor release. If it persists, report the game, version, time and time zone, and whether you are on a Switch or Harbor. |
| **2124-0041** | The console could not get a sign-in token for this game. | Report the game, with its title and version (see below). |
| **2219-4001** | In *Animal Crossing: New Horizons*, the online service rejected the save's stored island or resident credentials (for example, a save that previously went online on another network or was transferred from another console). | Confirm your OpenPak account is linked at [openpak.org/account](https://openpak.org/account) and that OpenPak is active after a reboot, then retry at the airport. If it persists, report the game version, time and time zone, and whether the save previously went online elsewhere or was transferred. |
| **2219-1028** | In *Animal Crossing: New Horizons*, an online request timed out—most commonly when uploading your passport or island profile because the Switch's MTU is larger than the network path supports (for example, MTU set to `1500` on PPPoE, CGNAT, a VPN, or a mobile hotspot). | Check [status.openpak.org](https://status.openpak.org) first, then open **System Settings → Internet → Internet Settings → [your network] → Change Settings → MTU** and set it to **`1400`** (Nintendo's default). If it is already `1400`, try **`1360`** or **`1300`**, save, and retry. If it still times out, test on another network (such as a phone hotspot) to rule out router or ISP packet drops. |
| **2306-0103** | In *Super Smash Bros. Ultimate*, posting or fetching an item in **Shared Content** could not complete—either because the item exceeded size limits, the request timed out, or Shared Content storage returned an error. | Retry posting or downloading in **Shared Content**, confirm the game is up to date, and keep uploads within the supported size limits (`32 MiB` per item, `256 MiB` total). You can also browse published items on [OpenSmash](https://smash.openpak.org). If **2306-0103** persists in Shared Content or appears in another Switch game, check [status.openpak.org](https://status.openpak.org) and report the game, version, action, time and time zone. |

### PICO PARK shows “Not Found”

For a private game, check that both players have the same game update. Wait
until the host sees **World Lobby** with an empty slot. Choose **Private**
and enter the seven digits shown on the host’s screen. The game can remember
an old ID, so check every digit before choosing **OK**.

On **Harbor v0.3.21 or later**, dismiss the error and retry **Private**
with the correct ID. Harbor resets the search timer automatically on
recognized game builds, including PICO PARK 1.0.8. You can stay in the
online menu. The fix applies on the joining device and leaves game files
unchanged.

If the current ID still fails, **leave the host in the lobby**. On the
joining device, return to the PICO PARK title screen, reopen **Online Play
Mode** and choose **Private** first. Try the same ID again. If the color
selection screen appears, choose **Connect**.

If that fails, create a new private room or switch hosts. For a public game,
try returning to the title screen and choosing **Public** first if the list
stays empty after a private search. Keep private IDs out of support channels.

If it keeps happening, report the time and time zone, both game versions,
whether you searched Public or Private first, and whether you reached the
color selection screen. The region warning alone does not establish a
network problem.

## Wii U error codes

| Code | What it means | What to do |
| --- | --- | --- |
| **0108** "Account has been banned" | The OpenPak account is suspended or has been deleted. | Write to [contact@openpak.org](mailto:contact@openpak.org) if you think this is a mistake. |

## Other problems

**The Switch stops at "Failed to apply 'openpak_ksp'" during boot.**
The console's firmware was updated while OpenPak was selected. Press POWER to continue, open
OpenPak Switch Patcher and select **Nintendo**. Select OpenPak again once the new firmware is supported.

**"Save Data Cloud not set up: dump prod.keys with Lockpick_RCM to sdmc:/switch/prod.keys and re-apply."** (or **`ksp-retail-modulus.bin`** on older releases)
OpenPak itself **is already enabled** — online play, Friend List, News and the OpenPak eShop all
work after you reboot, and you do not need to downgrade. Only Save Data Cloud was skipped because
OpenPak does not ship Nintendo's firmware key bytes. Dump `prod.keys` with Lockpick_RCM to
`sdmc:/switch/prod.keys`, update Switch Patcher from the OpenPak eShop if needed, select **OpenPak**
again and reboot — see [Switch setup — Cloud saves](setup/switch.md#cloud-saves).

**OpenPak Switch Patcher refuses to install.**
The console's firmware is not a supported version (23.0.0, 23.0.1, 23.5.0 or 23.6.0). The message names
the version the console runs.

**"Boot configuration changed; existing file preserved."**
Switch Patcher compares your current `bootloader/hekate_ipl.ini` against the backup snapshots it
saved in `/switch/openpak/system/` (`boot.original`, `boot.managed`, or `boot.absent`) and refuses
to overwrite if `hekate_ipl.ini` was edited outside the app (for example, when switching from
`payload=bootloader/payloads/fusee.bin` to `fss0=atmosphere/package3` or updating a CFW pack).
Make sure `bootloader/hekate_ipl.ini` uses a standard `fss0=atmosphere/package3` (or
`pkg3=atmosphere/package3`) entry, delete **only** `boot.original`, `boot.managed`, and
`boot.absent` (whichever exist) inside `/switch/openpak/system/` — keeping the folder and any other
files like `certificate.*` intact — then select **OpenPak** again.

**"OpenPak updated the Switch's network redirects."**
OpenPak added or changed services. Select OpenPak again and reboot.

<a id="switch-loader-conflicts"></a>

**Horizon-OC conflicts or eShop titles that fail to launch**

Use the [OpenPak + HOC mode](setup/switch.md#optional-horizon-oc-mode) in Switch
Patcher v0.3.43 or later. A separately installed Loader can override OpenPak’s
eShop support. Back up the SD card before removing other Loader modules or
manual HOC boot lines. Do not mix clock modules or edit the managed Loader.

To turn HOC off, select **OpenPak** or **Nintendo** and reboot. If an install
was interrupted, reopen the patcher to recover the HOC files. A conflict means
you should back up and move changed files out of the boot paths before retrying.
Previous files stay in `/switch/openpak/system/hoc/` as `*.original`.

If an old Loader caused a black screen, leave it out of boot paths. Version
0.3.43 cannot import its tuning. See [HOC tuning import](setup/switch.md#optional-horizon-oc-mode)
for the experimental offline option. Cancel if the source is unfamiliar.

If the console cannot start, power off and back up the card on a PC. Move these
patcher-managed files off the SD card, keeping their folder structure in your backup.

- `/atmosphere/kips/hoc.kip`
- `/switch/openpak/system/hoc/boot/hoc.kip`
- `/atmosphere/contents/00FF0000636C6BFF/exefs.nsp`
- `/atmosphere/contents/00FF0000636C6BFF/flags/boot2.flag`

Boot standard OpenPak and select **OpenPak** again to clear the managed state.
Leave the backups and your clock profiles in place.

**`sys-clk` says it is not running or will not connect.**

Check which setup you are using:

- **Using `OpenPak + HOC`:** `OpenPak + HOC` uses Horizon-OC's clock module instead of standard
  `sys-clk`, so `sys-clk-manager`, `sys-clk-overlay`, and `sys-clk-Editor` will not connect while
  HOC is enabled. Use `horizon-oc-overlay.ovl` instead. If you enabled HOC on Switch Patcher
  v0.3.43–v0.4.1 and see *"hoc-clk is not running"*, update Switch Patcher to the latest version,
  re-apply **OpenPak + HOC**, and reboot.
- **Switched off `OpenPak + HOC`:** selecting **OpenPak** or **Nintendo** removes the managed HOC
  clock module and leaves your earlier `sys-clk` files parked inactive in
  `/switch/openpak/system/hoc/` (`exefs.nsp.original` and `boot2.flag.original`). Restore those
  backups or reinstall `sys-clk` from its official GitHub release and reboot.
- **Installed `sys-clk` from the OpenPak eShop earlier:** the OpenPak eShop does not install
  background system modules for safety, so that download only copied the manager app without the
  background clock module. Install `sys-clk` directly from its official GitHub release
  (`retronx-team/sys-clk`) and reboot.

**Harbor crashes in a game on Android.**
Try another GPU driver first. Several crashes have been traced to particular driver versions.

**A game starts but online does not work.**
A game that launches is not proof that it works online. Check its notes on the titles page,
then report what you saw.

**Minecraft on Switch shows a Microsoft link and QR code that rejects my code.**
Minecraft always shows Microsoft’s own link (`microsoft.com/link`) and QR code
on screen, even while connected to OpenPak, so entering the code on Microsoft’s
page fails and the console stays stuck waiting. Ignore the Microsoft link and QR
code, take the **8-character code** shown on your Switch, open
[openpak.org/link](https://openpak.org/link) on your phone or computer, sign in
with your OpenPak account, and enter the code there. Your Switch will finish
signing in automatically a few seconds later. If it still does not connect after
approving the code, open **OpenPak Switch Patcher** while connected to the
internet, re-apply **OpenPak**, reboot the console, and confirm Minecraft is
updated to the latest version.

**Unexpected software downloads after rebooting or updating Switch Patcher.**
Older downloads from the OpenPak eShop now clear automatically once finished (or after 24 hours),
and the console no longer shares device identity when using a blanked serial or a third-party SD
pack. If you still see an unwanted download start after rebooting, cancel it on the HOME Menu,
update **OpenPak Switch Patcher**, select **OpenPak** again (which refreshes your console's unique
fallback sign-in certificate if it came from a shared SD pack), and reboot.

## Getting help (before or after login)

- **Discord** — Choose your language and platform in the [Help forum](https://discord.com/channels/1563490410607677582/1584941134587625702). Use **#bugs** for reproducible problems. Pakka can link a relevant video or ask for more details. [How public support works](chat-rules.md#getting-help)

- Watch [help videos on Discord](https://discord.com/channels/1563490410607677582/1584873543865466880) or open **Account → Video guides** in Companion.
- **Without signing in:**
  - Recovery & uninstall steps: [Start here — Uninstall and recovery](start-here.md#6-uninstall-and-recovery)
  - Public bug report in the matching repository (for example
    [`switch-patcher`](https://github.com/openpak/switch-patcher/issues),
    [`harbor`](https://github.com/openpak/harbor/issues) or
    [`website`](https://github.com/openpak/website/issues)) — see
    [reporting bugs](../contributors/reporting.md) for what to include.
  - Account lockouts or privacy requests: [contact@openpak.org](mailto:contact@openpak.org)
- **Signed in:** choose **Account → Help & support** in Companion or open a private request at [openpak.org/help](https://openpak.org/help). Say what
  happened, on which console or emulator, and what you already tried. You can attach one file
  (up to 10 MB): a screenshot, a redacted log or a crash report. Answers appear there and in the
  app.

Discord no longer opens new tickets. If you have an active ticket you originally
opened on Discord, start your private reply with its number, for example
`#123 I tried the guide and still see the same error`.

The Community app and [website](https://openpak.org/help) show the same
support tickets. Choose **Check for a guide before sending** to look for an
answer using your subject, category and description. This leaves your draft
open and sends no file. If the guide helps, you can leave without creating a
ticket. Otherwise, choose **Still need help?** and describe what you tried
and what happened. Review the text before sending. You can also submit
directly or use the website if your app lacks this option.

Pakka can answer a simple question about setup, game
updates or supported features and close the request. If you still need help,
reply in that ticket on either device. It reopens for the support team with
your earlier messages intact. If your app has no reply box on a closed ticket,
open the same request on the website. Include your game version and what
happened after you tried the steps.

Never attach passwords, session tokens, game files, firmware, keys, `prod.keys`, PRODINFO,
console dumps or raw unredacted captures.
