# PAMA-20940
Password Authentication Methods Analysis By Eyal And Daniel

Group_seed = 411644648
# Project Structure
The project has 3 parts - 
- [The Server](#the server)
- [The Attacker](#the attacker)
- [The Database Builder](#the database builder)

## The Server
A simple flask server that can implement several mitigations at once.
Supported mitigations are stated in `config.py`.
In addition, the server can save save passwords using different hashing methods such as `sha-256`.

## The Attacker
A client api for initiating 2 types of attacks - brute-force and password spraying.
The attacker supports many authentication methods such as `CPATCHA` and `TOTP`.

## The Database Builder
A Simple client API for registering users for the flask server.

# Usage
firstly we need to select our config, head over to config.py, scroll down and configure the following - 
- mitigations(which mitigations the server should run)
- hashing type(how the server should hash passwords and save them)
- attack type(how to attack the server)

then if you've changed your hashing type - make sure you've deleted the user.db file so we can create a new db with the correct hash types

now run the scripts in the following order - 
1. run `flask_server.py`- this will start the server
2. run `test_users.py` - this will register the users
3. run `attacker.py` - this will initiate the attack

that's it! go to `results/` to see your run's results

# Media
you can find screenshots of our work in `screenshots/` or you can watch a video of us running 
the whole system showcasing how it works.
click [HERE](https://drive.google.com/file/d/1AD5sFo6PRn2biy-VgCSe4Dn8dNR2rBvi/view?usp=drive_link) for the video.
