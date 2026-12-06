import React from 'react';
import {Audio, staticFile} from 'remotion';

export const AudioEngine: React.FC<{sceneIndex: number}> = ({sceneIndex}) => (
  <>
    <Audio src={staticFile('audio/music-bed.wav')} volume={0.16} loop />
    <Audio src={staticFile(`audio/sfx-${sceneIndex}.wav`)} volume={0.62} />
  </>
);
