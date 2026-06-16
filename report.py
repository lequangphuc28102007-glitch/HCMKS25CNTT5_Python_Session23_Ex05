from datetime import datetime
from colorama import (
    Fore,
    Style
)


def display_players(records):

    if not records:
        print(
            "Hệ thống chưa có dữ liệu người chơi."
        )
        return

    print(
        "\n--- DANH SÁCH NGƯỜI CHƠI ---"
    )

    for index, player in enumerate(
        records,
        start=1
    ):

        hp = player["hp"]

        if hp <= 0:
            status = "Đã gục ngã"
        elif hp < 50:
            status = "Nguy hiểm"
        elif hp < 100:
            status = "Ổn định"
        else:
            status = "Sung sức"

        print(
            f"{index}. "
            f"Mã: {player['player_id']} | "
            f"Tên: {player['name']} | "
            f"HP: {player['hp']} | "
            f"Mana: {player['mana']} | "
            f"Gold: {player['gold']} | "
            f"Level: {player['level']} | "
            f"Trạng thái: {status}"
        )


def show_leaderboard(records):

    if not records:
        print(
            "Hệ thống chưa có dữ liệu người chơi."
        )
        return

    ranking = sorted(
        records,
        key=lambda player: (
            player["level"],
            player["gold"],
            player["hp"]
        ),
        reverse=True
    )

    print(
        "\n--- BẢNG XẾP HẠNG "
        "NGƯỜI CHƠI ---"
    )

    for index, player in enumerate(
        ranking,
        start=1
    ):

        print(
            f"{index}. "
            f"{player['name']} | "
            f"Level: {player['level']} | "
            f"Gold: {player['gold']} | "
            f"HP: {player['hp']}"
        )


def export_player_report(records):

    report_time = datetime.now()

    with open(
        "player_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            f"Report Time: "
            f"{report_time}\n"
        )

        file.write(
            f"Total Players: "
            f"{len(records)}"
        )

    print(
        Fore.GREEN
        + "Đã xuất báo cáo!"
        + Style.RESET_ALL
    )