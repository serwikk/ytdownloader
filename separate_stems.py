from spleeter.separator import Separator
from utils.get_config import get_config


def main():
    config = get_config()
    path = config.get('path')


    separator = Separator('spleeter:4stems')
    output_path = f'{path}/separated'

    song = input("Ingresa el nombre del archivo de audio (con extensión, sin ruta): ")

    print(f"Separando el archivo '{song}' en stems...")

    separator.separate_to_file(f'{path}/{song}', output_path)

    print(f"Separación completada. Los stems se han guardado en '{output_path}'.")


if __name__ == "__main__":
    main()