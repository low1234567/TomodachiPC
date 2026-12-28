// The supported game versions, by the main program's build ID (exefs/main, 0x40..0x53). Each one has its own
// address tables: game_addresses/patches_<key>.h and runtime_<key>.h, with the same names. An unknown build ID is
// refused: there is no fallback table. tools/game_addresses.py reads this same file.
// An X-macro list (no include guard): GA_VERSION(key, label, main build ID) and
// GA_RELEASE(key, label, SHA-256 of exefs/main.npdm).
//
// 1.0.1 and 1.1.0 share one main program (and the same romfs), so they share one table and one build of the game
// code. Only their main.npdm differs: GA_RELEASE tells them apart for the start screen and the log.

GA_VERSION(v1_0_0, "1.0.0",         "AE16F71E002AF8CB059A9A74C4D90F34BA984892")
GA_VERSION(v1_0_1, "1.0.1 / 1.1.0", "909E904AF78AC1B8DEEFE97AB2CCDB51968F0EC7")
GA_VERSION(v2_0_0, "1.0.0",       "56BF85BD535413464CB75BB6C2683B6711E0BC0B")


GA_RELEASE(v1_0_1, "1.0.1", "f0fbe16569637adc67a35ed3d9d341ef012bca79cd4011e75f47ab6477b28c0a")
GA_RELEASE(v1_0_1, "1.1.0", "97eb5b50aab8a01952c3ac390ab57929138b4b030ce806e62d071e1fa6113257")
GA_RELEASE(v2_0_0, "Tomodachi Life 1.0.0", "ae4f7ea468182489aa46271e93d67db4010137cf9320fc77f7a3d04082a8ff03")
