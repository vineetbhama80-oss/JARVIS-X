import sys
import threading
import signal

from PyQt6.QtWidgets import QApplication

from audio.wakeword import detect_wake
from audio.listener import listen_loop
from audio.speaker import speak, stop_speaking
from ai.brain import ask_ai
from automation.browser import open_google
from automation.files import search_and_open

from core.statemanager import JarvisState
from ui.overlay import JarvisOverlay


# ==========================================
# GLOBAL STATE
# ==========================================

state = None
app = None


# ==========================================
# TEXT HANDLER
# ==========================================

def handle_text(text):

    print("Heard:", text)

    text = text.lower().strip()

    if not text:
        return


    # ======================================
    # STOP SPEAKING
    # ======================================

    if "stop" in text:

        stop_speaking()
        state.set_speaking(False)

        return


    # ======================================
    # OPEN GOOGLE
    # ======================================

    if "google" in text:

        speak(
            "Opening Google.",
            state
        )

        open_google()

        return


    # ======================================
    # SHUTDOWN JARVIS
    # ======================================

    if "shut down" in text or "exit" in text:

        speak(
            "Shutting down. Good day Sir!",
            state
        )

        QApplication.quit()

        return


    # ======================================
    # FILE OPERATIONS
    # ======================================

    if (
        "open" in text
        or "file" in text
        or "find" in text
    ):

        filename = text

        for word in [
            "open",
            "file",
            "find",
            "a",
            "the"
        ]:

            filename = filename.replace(
                word,
                ""
            )

        filename = filename.strip()


        if filename:

            if search_and_open(filename):

                speak(
                    "File opened.",
                    state
                )

            else:

                speak(
                    "File not found.",
                    state
                )

        return


    # ======================================
    # AI RESPONSE
    # ======================================

    reply = ask_ai(
        text,
        state
    )

    print(
        "SPEAK FUNCTION CALLED"
    )

    speak(
        reply[:250],
        state
    )


# ==========================================
# WAKE WORD LOOP
# ==========================================

def wake_loop():

    print("Wake word thread started.")
    print("Waiting for 'Jarvis'...")


    while True:

        try:

            if detect_wake():

                print("Jarvis activated.")

                state.set_listening(
                    True
                )


                # --------------------------
                # ACKNOWLEDGE WAKE WORD
                # --------------------------

                speak(
                    "Yes Sir.",
                    state
                )


                # --------------------------
                # LISTEN FOR COMMAND
                # --------------------------

                try:

                    listen_loop(
                        handle_text
                    )

                except Exception as e:

                    print(
                        "Listener Error:",
                        e
                    )


                # --------------------------
                # RETURN TO WAKE MODE
                # --------------------------

                state.set_listening(
                    False
                )

                print(
                    "Waiting for 'Jarvis' again..."
                )


        except Exception as e:

            print(
                "Wake Loop Error:",
                e
            )


# ==========================================
# SAFE EXIT HANDLER
# ==========================================

def signal_handler(
    sig,
    frame
):

    print(
        "\nExiting Jarvis..."
    )

    try:

        stop_speaking()

    except Exception:
        pass


    QApplication.quit()


# ==========================================
# APPLICATION START
# ==========================================

if __name__ == "__main__":

    signal.signal(
        signal.SIGINT,
        signal_handler
    )


    # --------------------------------------
    # CREATE QT APPLICATION
    # --------------------------------------

    app = QApplication(
        sys.argv
    )


    # --------------------------------------
    # CREATE STATE
    # --------------------------------------

    state = JarvisState()


    # --------------------------------------
    # CREATE OVERLAY
    # --------------------------------------

    overlay = JarvisOverlay(
        state
    )

    overlay.show()


    print(
        "================================="
    )

    print(
        "     JARVIS X PHASE 2"
    )

    print(
        "================================="
    )

    print(
        "Wake Engine: Vosk"
    )

    print(
        "Wake Word: Jarvis"
    )

    print(
        "Status: ACTIVE"
    )

    print(
        "================================="
    )


    # --------------------------------------
    # START WAKE WORD THREAD
    # --------------------------------------

    wake_thread = threading.Thread(
        target=wake_loop,
        daemon=True
    )

    wake_thread.start()


    # --------------------------------------
    # START QT EVENT LOOP
    # --------------------------------------

    sys.exit(
        app.exec()
    )