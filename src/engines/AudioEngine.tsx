import React from 'react';
import {Audio, staticFile} from 'remotion';

export const MusicBed: React.FC = () => (
  <Audio src={staticFile('audio/music-bed.wav')} volume={0.16} loop />
);

export const SceneSfx: React.FC<{index:number}> = ({index}) => (
  <Audio src={staticFile(`audio/sfx-${index}.wav`)} volume={0.62} />
);
