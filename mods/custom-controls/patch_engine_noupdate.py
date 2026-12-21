import sys, pathlib

p = pathlib.Path(sys.argv[1])
data = p.read_bytes()
needle = b'id: "FirmwareUpdateAvailable",\n      type: Prompt.Info,\n      title: "Update Now",'
assert data.count(needle) == 1
idx = data.find(needle)
post_needle = b"let prompt = PlanckGUI.views.prompts.post(messageObject)"
post_idx = data.find(post_needle, idx)
assert 0 < (post_idx - idx) < 300
repl = b"return; // fixstream disabled update popup".ljust(len(post_needle), b" ")
data = data[:post_idx] + repl + data[post_idx + len(post_needle):]

old_avail = b" ${model.displayVersion} is available"
assert data.count(old_avail) == 1
new_avail = b" ${model.displayVersion} Downgrade".ljust(len(old_avail), b" ")
assert len(new_avail) == len(old_avail)
data = data.replace(old_avail, new_avail, 1)

old_stats = b'text: "Send Anonymous Usage Statistics"'
new_stats = b'text: "Send your life story to inMusic"'
assert len(old_stats) == len(new_stats) and data.count(old_stats) == 1
data = data.replace(old_stats, new_stats, 1)

old_latest = b'text: "You\'re running the latest version"'
new_latest = b'text: "Club Edition by Crei-G & thykka  "'
assert len(old_latest) == len(new_latest) and data.count(old_latest) == 1
data = data.replace(old_latest, new_latest, 1)

pathlib.Path(sys.argv[2]).write_bytes(data)
print("VERIFIED: All 3 About/Update Easter Eggs ('Club Edition by Crei-G & thykka', 'Downgrade', 'Send your life story to inMusic') + disabled update popup written!")
