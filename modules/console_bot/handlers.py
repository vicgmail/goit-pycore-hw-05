# Handler functions for each command

from colorama import Fore # type: ignore
from functools import wraps


CONTACTS = {}


# Decorator to handle input errors for command functions
def input_error(func):
    @wraps(func)
    def inner(*args):
        try:
            if func.__name__ in ["add_contact", "change_contact"] and len(args[0]) < 2:
                raise ValueError()

            if len(args[0]) < 1:
                raise Exception()

            return func(*args)

        except ValueError:
            print(f"{Fore.RED}Please enter name and phone properly.{Fore.RESET}")
        except Exception:
            print(f"{Fore.RED}Please enter name.{Fore.RESET}")
    return inner


def hello():
    print("How can I help you?")


def show_all_contacts():
    for name, phone in CONTACTS.items():
        print(f"  {name}: {phone}")


@input_error
def add_contact(args):
    name = " ".join(args[:len(args)-1])
    phone = args[len(args)-1]
    CONTACTS[name] = phone
    print(f"Added contact {Fore.GREEN}{name}{Fore.RESET} with phone: {Fore.GREEN}{phone}{Fore.RESET}")


@input_error
def change_contact(args):
    name = " ".join(args[:len(args)-1])
    phone = args[len(args)-1]
    if name in CONTACTS:
        CONTACTS[name] = phone
        print(f"Changed contact {Fore.GREEN}{name}{Fore.RESET} to phone: {Fore.GREEN}{phone}{Fore.RESET}")
    else:
        print(f"Contact not found: {Fore.RED}{name}{Fore.RESET}")


@input_error
def delete_contact(args):
    if not args:
        print("Usage: delete_contact <name>")
        return
    name = " ".join(args)
    if name in CONTACTS:
        del CONTACTS[name]
        print(f"Deleted contact: {Fore.GREEN}{name}{Fore.RESET}")
    else:
        print(f"Contact not found: {Fore.RED}{name}{Fore.RESET}")


@input_error
def show_contact(args):
    if not args:
        print("Usage: show_contact <name>")
        return
    name = " ".join(args)
    if name in CONTACTS:
        print(f"{Fore.GREEN}{name}{Fore.RESET} has phone: {Fore.GREEN}{CONTACTS[name]}{Fore.RESET}")
    else:
        print(f"Contact not found: {Fore.RED}{name}{Fore.RESET}")