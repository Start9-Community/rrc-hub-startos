import { IMPOSSIBLE, VersionInfo } from '@start9labs/start-sdk'

export const current = VersionInfo.of({
  version: '0.3.2:3',
  releaseNotes: {
    en_US:
      'Rooms made with Create Room no longer become the property of whoever joins them first: that person could moderate the room and remove it.',
    es_ES:
      'Las salas creadas con Crear sala ya no pasan a ser propiedad de quien entra primero: esa persona podía moderar la sala y eliminarla.',
    de_DE:
      'Mit „Raum erstellen“ angelegte Räume gehören nicht mehr demjenigen, der als Erster beitritt: Diese Person konnte den Raum moderieren und entfernen.',
    pl_PL:
      'Pokoje utworzone akcją Utwórz pokój nie należą już do osoby, która dołączy jako pierwsza: mogła ona moderować pokój i go usunąć.',
    fr_FR:
      "Les salons créés avec Créer un salon n'appartiennent plus à la première personne qui les rejoint : elle pouvait modérer le salon et le supprimer.",
  },
  migrations: {
    up: async ({ effects }) => {},
    down: IMPOSSIBLE,
  },
})
