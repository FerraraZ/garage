// two versions of the part: the regular one hits two air pipes on this car and has to be trimmed
export default {
  undertray: {
    ask: 'Which undertray do you have?',
    ends: {
      mazdaspeed: { name: 'Mazdaspeed undertray', part: 'underTray', parts: ['underTray'], procedures: ['raiseFront', 'prepareUndertray', 'fitUnderCover', 'lowerFront', 'checkUndertray'] },
      regular: { name: 'Regular Miata undertray', why: 'It hits two air pipes on this car, so it has to be trimmed. The trimming is not in the service manual.', part: 'underTray', parts: ['trayRegular'],
        procedures: ['raiseFront', 'prepareUndertray', 'markUndertray', 'cutUndertray', 'fitUnderCover', 'lowerFront', 'checkUndertray'] },
    },
  },
};
