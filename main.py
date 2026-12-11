import slint
import asyncio
import os

main_window = slint.loader.slint_project.AppWindow()

async def mps_loop(window):
    while True:
        await asyncio.sleep(1)
        window.meat += 1
        print(f"Current meat: {window.meat}")

main_window = slint.loader.slint_project.AppWindow()
main_window.show()
slint.run_event_loop(mps_loop(main_window))
main_window.run()
