def run(self):
    print("SYMULACJA WILKA I OWIEC")
    print("========================")

    while (
            self.round_no < self.max_rounds
            and self.count_alive_sheep() > 0
    ):
        result = self.run_round()

        self.display_round_status(result)

    print("\n========================")
    print("SYMULACJA ZAKONCZONA")
    print("========================")

    print(f"Liczba wykonanych rund: {self.round_no}")

    alive = self.count_alive_sheep()
    eaten = SHEEP_COUNT - alive

    print(f"Zywe owce: {alive}")
    print(f"Zjedzone owce: {eaten}")

    if alive == 0:
        print("Powod: wilk zjadl wszystkie owce.")

    elif self.round_no >= self.max_rounds:
        print("Powod: osiagnieto limit rund.")
