from bleak import BleakClient, BleakScanner
import asyncio

# Variables definidas en el código de C del ejemplo
DEV_NAME = "Random Number Generator"
CHR_UUID = "88776655-8877-6655-8877-665588776655"

async def main():
    # Busca el dispositivo
    device = await BleakScanner.find_device_by_name(DEV_NAME)

    if device is None:
        print(f"Dispositivo \"{DEV_NAME}\" no encontrado")
        return

    # Este bloque inicia la conección, cuando el bloque se termina la conección se cierra
    async with BleakClient(device) as client:
        print(f"Conectado a {client.name} con dirección {client.address}")

        # Imprimir los servicios del dispositivo con sus caracteristicas
        print("\nServicios del dispositivo: ")
        for service in client.services:
            print(f"- Servicio \"{service.description}\" - {service.uuid}:")

            for char in service.characteristics:
                print(f"  - characteristica \"{char.description}\" - {char.uuid}")

            print()

        # Leer la caracteristica de numero random 10 veces
        for _ in range(10):
            data = await client.read_gatt_char(CHR_UUID)
            number = int.from_bytes(data[0:4], byteorder="little", signed=False)
            print(f"Se obtuvo el número: {number}")
            await asyncio.sleep(0.5)

asyncio.run(main())
