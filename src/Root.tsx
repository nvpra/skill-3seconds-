import React from 'react';
import {Composition} from 'remotion';
import {OtakuDuitVideo, VideoProps, defaultProps} from './Video';

export const RemotionRoot: React.FC = () => (
  <Composition
    id="OTAKDUIT"
    component={OtakuDuitVideo}
    durationInFrames={1800}
    fps={30}
    width={720}
    height={1280}
    defaultProps={defaultProps}
    calculateMetadata={({props}) => ({
      durationInFrames: Math.max(1, Math.ceil((props.durationSeconds || 60) * 30)),
    })}
  />
);
