module.exports = {
  webpack: {
    configure: (webpackConfig) => {
      const ignoreWarnings = [{ module: /node_modules\/source-map-loader/ }];
      webpackConfig.ignoreWarnings = ignoreWarnings;
      return webpackConfig;
    },
  },
};
