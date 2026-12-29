// The cars in the garage. The first one shows until the user picks another. `at`: the folder with its data/ and model/.
// To add one: node scripts/new-car.mjs, which also writes its line here. Guide: car-src/README.md
export default [
  { id: 'mx5-mazdaspeed-2005', name: '2005 Mazda MX-5 Mazdaspeed', at: '', saved: '' }, // was here before there were others, so what people saved for it has no prefix
  { id: 'chevrolet-silverado-1500-2013', name: '2013 Chevrolet Silverado 1500 LT Crew Cab', at: 'cars/chevrolet-silverado-1500-2013/' },
  { id: 'volvo-xc70-2004', name: '2004 Volvo XC70', at: 'cars/volvo-xc70-2004/' },
  { id: 'land-rover-defender-130-2023', name: '2023 Land Rover Defender 130 X-Dynamic SE', at: 'cars/land-rover-defender-130-2023/' },
];
